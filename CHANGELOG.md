# 更新日志

记录用户可感知的变化。执行细则以 `SKILL.md` 为准。

## v1.2.2 — 2026-12-06

### 新增

- `05` 增加「产品图」输出规则：推荐具体 SKU 时附正面包装 + 背面标签图/链接，标来源/日期/级别；图只用于版本核对，不作正品/成分/功效证据。
- `SKILL.md` Output Contract 增加对应一行。

## v1.2.1 — 2026-12-06

### 新增

- `01` 第 2.5 步增加「法规基准怎么选」：本地法规为底线、国际主流为参考、个体反应为终审；「取最严」只在不可逆 / 高风险 / 本地监管不可信 / 成本可承受时使用。
- `SKILL.md` Evidence Rules 增加对应一行。
- `tests/cases/cases.json` 增加 C11「欧盟更严是否照做」。

### 工程

- 决策用例从 10 个增加到 11 个；同步 README / 发布清单计数。

## v1.2.0 — 2026-12-06

### 新增

- `tests/cases/cases.json`：10 个决策回归场景，覆盖四个出口 + 范围外。
- `tests/check_cases.py`：用例结构校验 + 单份回答关键词 smoke test。
- CI 增加决策用例检查。

### 工程

- `tests/check_public.py` 的必需文件增加 cases / check_cases。

## v1.1.1 — 2026-12-05

### 变更

- README 安装区改成可复制的 AI 安装指令；不再在对话指令里写死 OpenCode / Claude Code 路径。
- `INSTALL.md` 保留手动安装路径，并注明“路径可能随运行时政策变化”。

## v1.1.0 — 2026-12-05

### 新增

- `INSTALL.md`：OpenCode / Claude Code / 项目内安装、验证、更新、常见问题。
- `CONTRIBUTING.md`：改规则、证据要求、PR 流程。
- README 增加安装与贡献入口。

### 工程

- `tests/check_public.py` 的必需文件增加 `INSTALL.md`、`CONTRIBUTING.md`。

## v1.0.0 — 2026-12-05

### 新增

- 首个公开版本：第 0 闸、三问、四出口、A–F 证据分级、版本检查。
- 完整问答案例 `examples/01-power-bank.md`：10000 vs 20000mAh、3 个真实型号、3C/版本核对。
- 个性化模板 `templates/preferences.md` 与显式偏好说明。
- 「下一步」可复制搜索关键词：一条一个代码块。
- 预算软约束：说“150 左右”按 120–180 看，不因超几块钱静默排除。
- 案例开头声明「虚构案例，无广告」。

### 工程

- 新增 `tests/check_public.py`：6 项公开包结构检查。
- 新增 `.github/workflows/check.yml`：push / PR 自动跑检查。
- 新增本 CHANGELOG、README 徽章、仓库 topics。

### 说明

- 公开包不含个人偏好、购买记录、健康信息或决策日志。
- 不构成医疗、法律或金融建议。
