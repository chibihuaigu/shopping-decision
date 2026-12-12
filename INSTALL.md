# 安装与使用

> 一句话：把整个 `shopping-decision/` 放进你的 agent skills 目录，之后直接说“帮我挑 X”。

## 1. 装到哪

**最快：把下面这句发给你的 AI 工具**（路径由它自己判断）：

```
请把 https://github.com/chibihuaigu/shopping-decision 安装到你的全局 skills 目录。
文件夹名保持 shopping-decision，确认 SKILL.md 在根目录；不要改仓库内容；如果目录已存在，先问我，不要覆盖；装完告诉我装在哪，并提醒我开新会话。
```

**手动装**：

| 运行时 | 全局 | 项目内 |
|---|---|---|
| OpenCode | `~/.config/opencode/skills/shopping-decision/` | `.opencode/skills/shopping-decision/` |
| Claude Code | `~/.claude/skills/shopping-decision/` | `.claude/skills/shopping-decision/` |
| 其他 | 其 skills 目录 | 确保 `SKILL.md` 在文件夹根目录 |

> 路径是 2026-12 的常见位置；运行时的 skills 政策可能变，以它的文档为准。

步骤：

1. 拿到**整个文件夹**，不是只复制 `SKILL.md`。
2. 放进对应目录，文件夹名保持 `shopping-decision/`。
3. 开一个新会话，让运行时重新加载 skills。
4. 验证：问“帮我挑个充电宝”，看它是否先问场景和预算，而不是直接推商品。

手动 `git clone`（一条一个代码块）：

**OpenCode**

```bash
git clone https://github.com/chibihuaigu/shopping-decision.git ~/.config/opencode/skills/shopping-decision
```

**Claude Code**

```bash
git clone https://github.com/chibihuaigu/shopping-decision.git ~/.claude/skills/shopping-decision
```

## 2. 第一次用

直接说需求，不用先背参数：

> “想买个充电宝，通勤 + 偶尔出差，iPhone 15，预算 150 左右，10000 还是 20000？”

它会先问 2–3 个会改变结论的问题，再查证、给结论。默认输出顺序：

1. 结论：买 / 不买 / 买哪个。
2. 理由：2–3 条，一条一件事。
3. 对比：多个候选时给一张小表。
4. 边界：缺什么 → 怎么补。
5. 下一步：可复制的搜索关键词。

完整证据链按需展开，不塞进第一屏。

## 3. 个性化（可选）

1. 把 `templates/preferences.md` 复制到 `个人笔记/preferences.md`（与 `SKILL.md` 同级的文件夹）。
2. 填价值排序、预算习惯、禁忌、已有装备。
3. 之后每次开始，它会先读这份文件。
4. 不写就不会自动变准；它不会训练你的数据。

## 4. 更新

- **git 安装**：`git -C <skills>/shopping-decision pull`
- **手动安装**：重新下载整个文件夹，覆盖旧文件；保留 `个人笔记/`。
- 更新后看 `VERSION` 和 `CHANGELOG.md`，确认版本和规则有没有变。

## 5. 常见问题

| 问题 | 处理 |
|---|---|
| 新会话里看不到 skill | 确认 `SKILL.md` 在文件夹根目录；重启或开新会话 |
| 它直接推商品，不问场景 | 确认加载的是本 skill；检查 `SKILL.md` frontmatter 的 `name` |
| 它读不到偏好 | 确认 `个人笔记/preferences.md` 存在，且与 `SKILL.md` 同级 |
| 它说“模型会学习” | 这是错的；本 skill 只做显式文件记忆 |
| 它给医疗建议 | 这超出范围；症状先就医 |
| 它说“保证最低价” | 价格不是准入项；平台实时价读不到时只能给区间 |

## 6. 卸载

删掉整个 `shopping-decision/` 文件夹即可。`个人笔记/` 是你自己的文件，不会被自动删除。
