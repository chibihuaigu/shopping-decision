# 决策回归用例

`cases.json` 是 15 个场景，覆盖四个出口 + 范围外 + 待澄清。它不是“标准答案”，而是防退化的检查表。

## 用例字段

| 字段 | 含义 |
|---|---|
| `id` | 唯一编号，C01–C12 |
| `title` | 一句话场景 |
| `input` | 用户原话 |
| `expected_exit` | 期望出口：能买 / 不能买 / 能买待核 / 不必买 / 范围外 |
| `expected_signals` | 回答里应出现的关键词 |
| `boundary_signals` | 边界行应提到的关键词 |
| `forbidden_signals` | 不应出现的话 |
| `why` | 为什么这样判 |

## 跑结构检查

```bash
python3 tests/check_cases.py
```

## 检查某个回答

```bash
python3 tests/check_cases.py --answer C07 answer.txt
```

它只做关键词 smoke test，不替代人工判断；同义词、语气、推理质量仍要人看。

## 加用例

1. 复制一个对象，改 `id`（C11 起）。
2. 写清 `input`、`expected_exit`、`expected_signals`、`boundary_signals`。
3. 跑 `python3 tests/check_cases.py`。
4. 在 `CHANGELOG.md` 记一条。
