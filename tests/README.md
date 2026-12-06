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

## 决策用例

`tests/cases/cases.json` 有 10 个场景，覆盖四个出口 + 范围外。
`python3 tests/check_cases.py` 校验用例结构；`--answer` 可以对一份回答做关键词 smoke test。
详见 `tests/cases/README.md`。

## 不检查什么

- **个人敏感词**：姓名、城市、健康信息等由源仓库的本地 hook 兜底；公开 CI 不写这些词。
- **浏览器/渲染测试**：这个 skill 是 Markdown 规则包，没有网页 UI。
