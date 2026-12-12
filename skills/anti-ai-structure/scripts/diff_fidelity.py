#!/usr/bin/env python3
"""
改后 Diff 保真预检脚本（零第三方依赖）
用途：对比原稿与润色后文稿，提取精准改动块，确定性捕捉：
  1. 学术限定词消失 & 绝对化强词冒出
  2. [待核验] 等硬工作标记丢失或变动
  3. 数字、年份、括号引文、引号原话的新增/删除/改动
  4. 项目术语表（--glossary）口径漂移或禁替词渗入
  5. 大幅扩写片段（防润色编造细节）

输出一份紧凑的 Markdown 预检包（可选 JSON），供独立盲审窗口配合
references/03_保真审计卡_改后Diff核验.md 进行语义核验。
"""

import argparse
import difflib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional, Tuple


# 学术限定词库（范围、条件、频率、不确定、让步与非全称界定）
HEDGES = [
    "并非必然", "未必能", "尚不足以", "不足以", "不等于", "不等同于",
    "在许多", "在不少", "在部分", "在多数", "在某种程度上", "一定程度上",
    "从某种意义上", "仅在", "只在", "只有在", "除非", "若非",
    "并非", "未必", "多数", "大多数", "少数", "部分", "局部",
    "往往", "可能", "或许", "也许", "似乎", "倾向于", "大致",
    "相对", "有限", "尚待", "初步", "近似", "至少", "通常", "一般而言",
]

# 绝对化强词库（警惕把限定判断偷偷拉升成全称/铁律）
ABSOLUTES = [
    "毫无疑问", "无一例外", "彻底", "完全", "绝对", "必然", "必定",
    "注定", "无疑", "证明了", "早已", "永远", "从来", "一切", "所有",
    "全面", "唯一", "总是", "必然导致", "彻底瓦解", "全面解体",
]

# 硬标记正则：[待核验] / [页码待核验] / [具体出处待核验] / [待补...]
RE_VERIFY_TAG = re.compile(r"\[(?:[^\]]*(?:待核验|待补|待查|待确认|TODO|FIXME)[^\]]*)\]")
# 括号学术引文（如 (Goffman, 1982: 47)、（布迪厄，2015）、(2018)）
RE_CITATION = re.compile(
    r"[（(][^（）()]{1,45}?(?:1[6-9]\d{2}|20\d{2})[^（）()]{0,20}?[）)]"
)
# 数字与百分比/年份
RE_NUMBER = re.compile(r"\d+(?:\.\d+)?%?")
# 中文引号与直角引号内容
RE_QUOTE = re.compile(r"(?:“([^”]{2,80})”|「([^」]{2,80})」)")
# 汉字计数
RE_ZH = re.compile(r"[\u4e00-\u9fff]")


def zh_len(text: str) -> int:
    return len(RE_ZH.findall(text))


def split_paragraphs(text: str) -> List[str]:
    """按非空段落切分，保留行首标题与正文顺序。"""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    paras = []
    buf = []
    for line in text.split("\n"):
        if line.strip() == "":
            if buf:
                paras.append("\n".join(buf).strip())
                buf = []
        else:
            buf.append(line.rstrip())
    if buf:
        paras.append("\n".join(buf).strip())
    return paras


def split_sentences(para: str) -> List[str]:
    """中文句级切分，保留句末标点。"""
    parts = re.split(r"(?<=[。！？；\n])", para)
    return [p.strip() for p in parts if p.strip()]


# 含否定前导的复合保护词（避免把“并非必然”误计为绝对词“必然”）
NEGATED_ABSOLUTE_GUARDS = [
    "并非必然", "并不必然", "未必必然", "不必然", "并非彻底", "并非完全",
    "并非唯一", "并非绝对", "并非所有", "并非总是", "绝非唯一", "并非全面",
]


def count_terms(text: str, terms: List[str], mask_first: Optional[List[str]] = None) -> Counter:
    """按长词优先统计词项频次，避免子串重复计数（如‘并非必然’与‘并非’）。"""
    masked = text
    if mask_first:
        for guard in sorted(set(mask_first), key=len, reverse=True):
            masked = masked.replace(guard, "■" * len(guard))
    ordered = sorted(set(terms), key=len, reverse=True)
    counts: Counter = Counter()
    for term in ordered:
        hits = re.findall(re.escape(term), masked)
        if hits:
            counts[term] = len(hits)
            masked = masked.replace(term, "□" * len(term))
    return counts


def extract_quotes(text: str) -> Counter:
    found = []
    for m in RE_QUOTE.finditer(text):
        q = m.group(1) or m.group(2)
        if q:
            found.append(q.strip())
    return Counter(found)


def load_glossary(path: Optional[Path]) -> List[Tuple[str, List[str]]]:
    """
    加载项目术语表。每行格式支持：
      核心术语
      核心术语|禁替词1,禁替词2
    忽略空行与 # 注释行。
    """
    if not path:
        return []
    entries: List[Tuple[str, List[str]]] = []
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "|" in line:
            term, bad_str = line.split("|", 1)
            bads = [b.strip() for b in re.split(r"[,，、;/]", bad_str) if b.strip()]
            entries.append((term.strip(), bads))
        else:
            entries.append((line, []))
    return entries


def counter_diff(before: Counter, after: Counter) -> Tuple[List[str], List[str]]:
    """返回 (减少项列表, 新增项列表)。"""
    lost = []
    added = []
    for k in sorted(set(before.keys()) | set(after.keys())):
        b, a = before.get(k, 0), after.get(k, 0)
        if b > a:
            lost.append(f"{k}({b}→{a})" if a > 0 else f"{k}×{b}")
        elif a > b:
            added.append(f"{k}({b}→{a})" if b > 0 else f"{k}×{a}")
    return lost, added


def inspect_block(
    idx: int,
    op: str,
    before_text: str,
    after_text: str,
    glossary: List[Tuple[str, List[str]]],
) -> Dict:
    flags: List[str] = []
    details: Dict[str, List[str]] = {}

    # 1. 限定词消失 / 绝对词冒出
    h_lost, h_added = counter_diff(
        count_terms(before_text, HEDGES), count_terms(after_text, HEDGES)
    )
    a_lost, a_added = counter_diff(
        count_terms(before_text, ABSOLUTES, NEGATED_ABSOLUTE_GUARDS),
        count_terms(after_text, ABSOLUTES, NEGATED_ABSOLUTE_GUARDS),
    )
    if h_lost:
        flags.append("限定词消失")
        details["lost_hedges"] = h_lost
    if a_added:
        flags.append("新增绝对词")
        details["added_absolutes"] = a_added

    # 2. [待核验] 等工作标记
    t_lost, t_added = counter_diff(
        Counter(RE_VERIFY_TAG.findall(before_text)),
        Counter(RE_VERIFY_TAG.findall(after_text)),
    )
    if t_lost:
        flags.append("硬标记丢失")
        details["lost_verify_tags"] = t_lost
    if t_added:
        details["added_verify_tags"] = t_added

    # 3. 括号引文与数字/年份
    c_lost, c_added = counter_diff(
        Counter(RE_CITATION.findall(before_text)),
        Counter(RE_CITATION.findall(after_text)),
    )
    if c_lost or c_added:
        flags.append("引文变动")
        if c_lost:
            details["lost_citations"] = c_lost
        if c_added:
            details["added_citations"] = c_added

    n_lost, n_added = counter_diff(
        Counter(RE_NUMBER.findall(before_text)),
        Counter(RE_NUMBER.findall(after_text)),
    )
    if n_lost or n_added:
        flags.append("数字/年份变动")
        if n_lost:
            details["lost_numbers"] = n_lost
        if n_added:
            details["added_numbers"] = n_added

    # 4. 引号原话变动
    q_lost, q_added = counter_diff(
        extract_quotes(before_text), extract_quotes(after_text)
    )
    if q_lost or q_added:
        flags.append("引号内容变动")
        if q_lost:
            details["lost_quotes"] = q_lost
        if q_added:
            details["added_quotes"] = q_added

    # 5. 术语口径核查
    if glossary:
        g_issues = []
        for term, forbidden in glossary:
            b_cnt = before_text.count(term)
            a_cnt = after_text.count(term)
            if b_cnt > a_cnt:
                hit_bad = [f for f in forbidden if after_text.count(f) > before_text.count(f)]
                note = f"术语「{term}」{b_cnt}→{a_cnt}"
                if hit_bad:
                    note += f"（疑似替为：{'/'.join(hit_bad)}）"
                g_issues.append(note)
            elif forbidden:
                hit_bad = [f for f in forbidden if after_text.count(f) > before_text.count(f)]
                if hit_bad:
                    g_issues.append(f"疑似渗入「{term}」禁替词：{'/'.join(hit_bad)}")
        if g_issues:
            flags.append("术语口径漂移")
            details["glossary_issues"] = g_issues

    # 6. 大幅扩写 / 防编造预警
    b_zh = zh_len(before_text)
    a_zh = zh_len(after_text)
    if (op == "insert" and a_zh >= 15) or (
        b_zh > 0 and (a_zh - b_zh) >= 25 and (a_zh / b_zh) >= 1.35
    ):
        flags.append("大幅扩写/防编造")
        details["expansion"] = [f"汉字数 {b_zh}→{a_zh}（净增 +{a_zh - b_zh}）"]

    return {
        "id": idx,
        "op": op,
        "before": before_text,
        "after": after_text,
        "before_zh": b_zh,
        "after_zh": a_zh,
        "flags": flags,
        "details": details,
    }


def extract_diff_blocks(
    before_full: str,
    after_full: str,
    glossary: List[Tuple[str, List[str]]],
) -> List[Dict]:
    """先段落级对齐，对 replace 段落再做句级精切，使审计块紧凑精准。"""
    b_paras = split_paragraphs(before_full)
    a_paras = split_paragraphs(after_full)
    p_matcher = difflib.SequenceMatcher(None, b_paras, a_paras, autojunk=False)

    blocks: List[Dict] = []
    idx = 0

    for tag, i1, i2, j1, j2 in p_matcher.get_opcodes():
        if tag == "equal":
            continue
        if tag == "delete":
            for p in b_paras[i1:i2]:
                idx += 1
                blocks.append(inspect_block(idx, "delete", p, "", glossary))
        elif tag == "insert":
            for p in a_paras[j1:j2]:
                idx += 1
                blocks.append(inspect_block(idx, "insert", "", p, glossary))
        elif tag == "replace":
            sub_b = b_paras[i1:i2]
            sub_a = a_paras[j1:j2]
            # 段落数相等时逐段配对切句，避免把多个独立修改段混成一大块
            if len(sub_b) == len(sub_a):
                pairs = list(zip(sub_b, sub_a))
            else:
                pairs = [("\n".join(sub_b), "\n".join(sub_a))]
            for pb, pa in pairs:
                b_sents = split_sentences(pb)
                a_sents = split_sentences(pa)
                s_matcher = difflib.SequenceMatcher(None, b_sents, a_sents, autojunk=False)
                for stag, si1, si2, sj1, sj2 in s_matcher.get_opcodes():
                    if stag == "equal":
                        continue
                    b_chunk = "".join(b_sents[si1:si2])
                    a_chunk = "".join(a_sents[sj1:sj2])
                    idx += 1
                    blocks.append(inspect_block(idx, stag, b_chunk, a_chunk, glossary))

    return blocks


def global_anchor_summary(
    before_full: str,
    after_full: str,
    glossary: List[Tuple[str, List[str]]],
) -> Dict:
    t_lost, t_added = counter_diff(
        Counter(RE_VERIFY_TAG.findall(before_full)),
        Counter(RE_VERIFY_TAG.findall(after_full)),
    )
    c_lost, c_added = counter_diff(
        Counter(RE_CITATION.findall(before_full)),
        Counter(RE_CITATION.findall(after_full)),
    )
    n_lost, n_added = counter_diff(
        Counter(RE_NUMBER.findall(before_full)),
        Counter(RE_NUMBER.findall(after_full)),
    )
    h_lost, h_added = counter_diff(
        count_terms(before_full, HEDGES), count_terms(after_full, HEDGES)
    )
    a_lost, a_added = counter_diff(
        count_terms(before_full, ABSOLUTES, NEGATED_ABSOLUTE_GUARDS),
        count_terms(after_full, ABSOLUTES, NEGATED_ABSOLUTE_GUARDS),
    )

    glossary_diff = []
    for term, forbidden in glossary:
        bc, ac = before_full.count(term), after_full.count(term)
        bad_added = [
            f"{f}({before_full.count(f)}→{after_full.count(f)})"
            for f in forbidden
            if after_full.count(f) > before_full.count(f)
        ]
        if bc != ac or bad_added:
            glossary_diff.append(
                {
                    "term": term,
                    "before": bc,
                    "after": ac,
                    "forbidden_added": bad_added,
                }
            )

    return {
        "before_zh": zh_len(before_full),
        "after_zh": zh_len(after_full),
        "verify_tags": {"lost": t_lost, "added": t_added},
        "citations": {"lost": c_lost, "added": c_added},
        "numbers": {"lost": n_lost, "added": n_added},
        "hedges": {"lost": h_lost, "added": h_added},
        "absolutes": {"lost": a_lost, "added": a_added},
        "glossary": glossary_diff,
    }


def render_markdown(
    before_path: Path, after_path: Path, summary: Dict, blocks: List[Dict]
) -> str:
    flagged = [b for b in blocks if b["flags"]]
    clean = [b for b in blocks if not b["flags"]]

    lines = [
        "# Diff 保真预检包（供独立盲审使用）",
        "",
        f"- **原稿**：`{before_path.name}`（{summary['before_zh']} 汉字）",
        f"- **改稿**：`{after_path.name}`（{summary['after_zh']} 汉字，净变动 {summary['after_zh'] - summary['before_zh']:+d} 字）",
        f"- **变动块总计**：{len(blocks)} 处（**脚本标红高关注 {len(flagged)} 处**｜常规改动 {len(clean)} 处）",
        "",
        "## 一、全篇硬锚点与限定强度总览",
        "",
    ]

    def fmt_pair(label: str, lost: List[str], added: List[str]) -> str:
        if not lost and not added:
            return f"- **{label}**：无全局变动"
        parts = []
        if lost:
            parts.append(f"减少/消失：`{'、'.join(lost)}`")
        if added:
            parts.append(f"新增：`{'、'.join(added)}`")
        return f"- **{label}**：{'；'.join(parts)}"

    lines.append(
        fmt_pair(
            "`[待核验]` 类工作标记",
            summary["verify_tags"]["lost"],
            summary["verify_tags"]["added"],
        )
    )
    lines.append(
        fmt_pair(
            "括号学术引文",
            summary["citations"]["lost"],
            summary["citations"]["added"],
        )
    )
    lines.append(
        fmt_pair(
            "数字与年份",
            summary["numbers"]["lost"],
            summary["numbers"]["added"],
        )
    )
    lines.append(
        fmt_pair(
            "学术限定词（全局净变）",
            summary["hedges"]["lost"],
            summary["hedges"]["added"],
        )
    )
    lines.append(
        fmt_pair(
            "绝对化强词（全局净变）",
            summary["absolutes"]["lost"],
            summary["absolutes"]["added"],
        )
    )

    if summary["glossary"]:
        g_strs = []
        for g in summary["glossary"]:
            s = f"「{g['term']}」{g['before']}→{g['after']}"
            if g["forbidden_added"]:
                s += f"（新增禁替词：{'、'.join(g['forbidden_added'])}）"
            g_strs.append(s)
        lines.append(f"- **术语口径表变动**：{'；'.join(g_strs)}")
    else:
        lines.append("- **术语口径表变动**：无变动（或未提供术语表）")

    lines.extend(["", "## 二、脚本标红改动块（盲审优先排查）", ""])
    if not flagged:
        lines.append("（未触发硬标红信号，仍须通扫第三节防因果反转或隐蔽偏义。）")
    else:
        for b in flagged:
            tag_str = "｜".join(b["flags"])
            lines.append(f"### 块 #{b['id']} `[{b['op']}]` — 【{tag_str}】")
            for k, vals in b["details"].items():
                lines.append(f"- 预检线索 `{k}`：{'；'.join(vals)}")
            lines.append(f"- **原句**：{b['before'] or '（无／新增段）'}")
            lines.append(f"- **改句**：{b['after'] or '（已整句删除）'}")
            lines.append("")

    lines.extend(["## 三、其余常规改动块（通扫防语义/重心偏移）", ""])
    if not clean:
        lines.append("（无其余改动块。）")
    else:
        for b in clean:
            lines.append(f"- **块 #{b['id']} `[{b['op']}]`**")
            lines.append(f"  - 原：{b['before'] or '（无）'}")
            lines.append(f"  - 改：{b['after'] or '（删）'}")

    return "\n".join(lines).strip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="改后 Diff 保真预检工具")
    parser.add_argument("before", type=Path, help="修改前原稿路径")
    parser.add_argument("after", type=Path, help="修改后稿件路径")
    parser.add_argument("--glossary", type=Path, default=None, help="可选术语口径表路径")
    parser.add_argument("--out", type=Path, default=None, help="Markdown 报告输出路径")
    parser.add_argument("--json", dest="json_out", type=Path, default=None, help="JSON 结果输出路径")
    args = parser.parse_args()

    if not args.before.exists() or not args.after.exists():
        print("错误：找不到原稿或改稿文件。", file=sys.stderr)
        return 1

    before_text = args.before.read_text(encoding="utf-8-sig")
    after_text = args.after.read_text(encoding="utf-8-sig")
    glossary = load_glossary(args.glossary)

    blocks = extract_diff_blocks(before_text, after_text, glossary)
    summary = global_anchor_summary(before_text, after_text, glossary)
    md = render_markdown(args.before, args.after, summary, blocks)

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(md, encoding="utf-8")
    else:
        sys.stdout.write(md)

    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(
            json.dumps({"summary": summary, "blocks": blocks}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
