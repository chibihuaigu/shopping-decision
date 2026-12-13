# 公开包检查

`tests/check_public.py` 是公开仓库的结构检查，GitHub Actions 在 push / PR 时自动跑。

## 本地运行

```bash
python3 tests/check_public.py
```

## 检查什么

1. 必需文件存在：`SKILL.md`、`00`–`06`、品类模板、案例、`CHANGELOG.md`、CI。
2. `SKILL.md` 的 YAML frontmatter 有 `name` 和 `description`。
3. Markdown 内部链接能解析到真实文件。
4. 表格列数一致。
5. 代码块闭合。
6. 公开包不含内部路径、内部文件名或绝对路径。
7. `VERSION` / `SKILL.md` / `CHANGELOG.md` 的版本一致。

## 决策用例

`tests/cases/cases.json` 有 22 个场景，覆盖四个出口 + 范围外 + 待澄清。
`python3 tests/check_cases.py` 校验用例结构；`--answer` 可以对一份回答做关键词 smoke test。
C16/C17 在 `tests/fixtures/answer-c16.md`、`answer-c17.md` 有示例回答；`check_cases.py` 会自动跑关键词 smoke test。
详见 `tests/cases/README.md`。

## 回答格式检查

`tests/check_format.py` 对四个 fixture 做结构 smoke test：

- `answer-sample.md`：完整模式，9 项（结论 / 边界 / 状态 / 决策路径 / 证据链 / 反例 / 查不到 / 剩余风险 / 下一步）。
- `answer-quick.md`：快答模式，5 项（结论 / 边界 / 状态 / 证据链 / 下一步）。
- `answer-ask.md`：反问模式，1–2 个问句、≤220 字，不要求证据表。
- `answer-followup.md`：追问模式，5 项（结论 / 边界 / 状态 / 证据链 / 下一步），不要求决策路径和依据类型。

```bash
python3 tests/check_format.py
```

`--answer <file> --mode quick|full|ask|followup` 可以检查任意回答；它只查结构，不判断推理质量。

## 不检查什么

- **个人敏感词**：姓名、城市、健康信息等由源仓库的本地 hook 兜底；公开 CI 不写这些词。
- **浏览器/渲染测试**：这个 skill 是 Markdown 规则包，没有网页 UI。
