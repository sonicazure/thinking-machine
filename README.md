# thinking-machines

个人系统性思考、写作与诊断 Skill 的统一真源仓库。所有运行态技能集中维护在 `skills/` 目录，经由 `sync-skills.ps1` 以目录联接（Junction）实时挂载至本机 AI 工作台（默认：`C:\Users\narra\.gemini\config\skills\`），外围研究素材与实战复盘则隔离存放于 `workspaces/`，避免污染运行态上下文。

## 目录结构

```text
D:\Coding Project\thinking-machines\
├── README.md                          # 本说明文档
├── CHANGELOG.md                       # 跨技能演化日志
├── sync-skills.ps1                    # 一键同步与健康校验脚本（默认 Junction 实时挂载）
├── skills\                            # 【唯一真源】所有运行态 Skill
│   ├── anti-ai-structure\             # 反 AI 表意结构清洗、社科思辨纠偏与改后 Diff 盲审
│   └── precedent-dialectics\          # 先例辩证法：历史取舍、反噬演进与结构迁移系统
└── workspaces\                        # 【外围研发仓】长案例库、实战复盘与素材箱（不进运行态）
    └── precedent-dialectics\
        ├── cases\                     # 活体先例档案库
        ├── field-runs\                # 真实难题拆解后的实战复盘
        └── inbox\                     # 刷 X / GitHub / 读书随手收集的原始片段
```

## 快速同步与新增 Skill

### 1. 同步全部 Skill 到默认 AI 工作台（目录联接，改完即生效）
```powershell
cd "D:\Coding Project\thinking-machines"
.\sync-skills.ps1
```

### 2. 如需纯复制模式（不建联接，适用于跨工具兼容或只读打包）
```powershell
.\sync-skills.ps1 -Mode Copy
```

### 3. 同步到其他 AI 工作台（如 Codex / Claude Code）
```powershell
.\sync-skills.ps1 -TargetDir "$env:USERPROFILE\.codex\skills"
```

### 4. 新增一个 Skill 的标准流程
1. 在 `skills\<new-skill-name>\` 下创建 `SKILL.md`（含合法 YAML frontmatter）及一层扁平 `references\`；
2. 若有长期素材与实战积累需求，在 `workspaces\<new-skill-name>\` 建立外围研发目录；
3. 运行 `.\sync-skills.ps1` 挂载至 AI 工作台，新开对话即可自动发现。
