# 购物决策 Skill（Shopping Decision）

[![check](https://github.com/chibihuaigu/shopping-decision/actions/workflows/check.yml/badge.svg)](https://github.com/chibihuaigu/shopping-decision/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![version](https://img.shields.io/github/v/tag/chibihuaigu/shopping-decision?label=version)](https://github.com/chibihuaigu/shopping-decision/tags)

一个面向中文电商的购买决策 skill：先判断需求是否成立，再判断品类、监管类别和版本，最后用证据分级与四个出口给出可执行的结论。

**先看一次完整问答**：[`examples/01-power-bank.md`](examples/01-power-bank.md)（用户说不清 10000 还是 20000，看它怎么问、怎么选）。

版本变化见 [`CHANGELOG.md`](CHANGELOG.md)。

## 它能做什么

- 把“我要买 X”拆成场景、品类、监管类别和关键参数
- 区分“能买 / 不能买 / 能买待核 / 不必买”
- 识别价格陷阱、规格偷换、同名产品新旧版本、刷评和同源软文
- 给结论时同时给证据边界、决策路径、反例、查不到项和剩余风险
- 每条推荐标「依据类型」：标准 / 独立测试 / 厂商宣称 / 经验值 / 判断
- 分清「一个 SKU ≠ 一个平台 ≠ 全市场」；读不到就说读不到
- 最后推荐只给 1 主推 + 1 备选 + 1 兜底

## 什么时候用

- “帮我挑 X”“要不要买 X”“这个链接值不值”
- 比较产品、价格、规格、渠道或评价
- 判断一篇测评、榜单或宣传是否可信
- 查产品的备案、成分、执行标准或版本

## 不适用

- 医疗诊断（眼、耳、皮肤、呼吸等症状先就医）
- 投资、投机、收藏品价格判断
- 纯审美口味（颜色、味道、手感）
- 限时抢购、已经付款只差支付

## 安装

**最快：把下面这句发给你的 AI 工具**（它会自己找到全局 skills 目录并安装）：

```
请把 https://github.com/chibihuaigu/shopping-decision 安装到你的全局 skills 目录。
文件夹名保持 shopping-decision，确认 SKILL.md 在根目录；不要改仓库内容；如果目录已存在，先问我，不要覆盖。
装完不要只回“装好了”：用 3–5 句话告诉我——怎么触发（给 2 个例句）、第一次用要准备什么、偏好文件放哪、哪些事它不做；并提醒我开新会话。
```

不想让 AI 装，也可以手动 `git clone`；命令、更新和常见问题见 [`INSTALL.md`](INSTALL.md)。

## 装完怎么用

先试一句：

> 帮我挑一个 10000mAh 充电宝，预算 150 左右，偶尔出差。

它会先问 2–3 个只有你知道的问题（场景、预算、禁忌），再给结论 + 证据边界。想让它记住偏好，把 `templates/preferences.md` 复制到你的私有笔记（例如 `个人笔记/preferences.md`），不要提交到公开仓库。

## 文件结构

```
shopping-decision/
├── SKILL.md                 # 入口：何时用、六步、四出口、证据规则
├── 00-适用范围.md           # 第 0 闸、三问、四出口
├── 01-筛选流程.md           # 六步、监管类别、决策卡
├── 02-踩坑记录.md           # 价格、刷评、版本坑
├── 03-信息获取边界.md       # 平台可读性、渠道、账号风险
├── 04-决策心理.md           # 选择过载、收尾机制
├── 05-输出格式.md           # 三闸、输出模板、二十一问
├── 06-语料污染防护.md       # A–F 来源分级、GEO 污染
├── 品类/
│   ├── 风险图谱.md          # 品类风险索引
│   └── _模板.md             # 新品类模板
├── templates/
│   └── preferences.md       # 私有偏好模板（复制到 个人笔记/ 后使用）
├── examples/
│   └── 01-power-bank.md    # 问答案例：10000 vs 20000mAh 怎么选
├── tests/
│   ├── check_public.py      # 公开包结构检查（7 项）
│   ├── check_cases.py       # 决策用例校验
│   ├── README.md            # 检查说明
│   └── cases/
│       ├── cases.json       # 22 个决策回归场景
│       └── README.md        # 用例说明
├── .github/
│   └── workflows/
│       └── check.yml        # CI：push / PR 自动跑检查
├── CHANGELOG.md             # 版本更新日志
├── INSTALL.md               # 安装、更新、常见问题
├── CONTRIBUTING.md          # 改规则 / 提 PR 的流程
└── README.md
```

## 它会越用越准吗？

会，但**不是模型自动学习**，而是“显式记忆”：

1. 把 `templates/preferences.md` 复制到你自己的私有笔记（例如 `个人笔记/preferences.md`）。
2. 每次你明确说出偏好、纠正一次推荐、或完成一次购买，agent 就往里补一条。
3. 下次开始时，agent 先读这份偏好，再给结论。

它不会偷偷训练、不会自动变聪明；**你不写、不纠正，它就不会变准。**  
公开包只带空白模板，不包含任何人的真实偏好或购买记录。

## 核心概念

- **第 0 闸**：先问需求是否成立，不把“买”当成默认答案。
- **三问**：具体标的、可核资质、试错成本。
- **四出口**：能买 / 不能买 / 能买待核 / 不必买。
- **A–F 来源分级**：政府/标准 > 消协/检测 > 官媒 > 官网/自费测评 > 电商/自媒体 > 聚合站。
- **证据边界**：每条结论下写清“缺什么 → 影响哪个判断 → 怎么补”。
- **版本检查**：同名产品可能有新老包装/配方/级数；先核包装、级数、备案号、生产日期。

## 测试状态

- T18：12/12 场景出口一致（2026-11-22）
- T19：同名产品新旧版本隐藏场景，换模型后 5/5 通过（2026-11-29）
- 公开包结构检查：`tests/check_public.py`（7 项，CI 自动跑）
- 决策回归用例：22 个（`tests/cases/`，CI 自动校验）

## 隐私

这个公开包**不包含**个人购买记录、健康信息、个人偏好或决策日志；示例中的具体品牌/地点已匿名化。

## 参与改进

规则改动、事实纠错或案例补充，先看 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## License

MIT。允许使用、复制、修改、合并、发布、分发、再许可和/或销售本软件，但需保留版权声明和许可声明；不提供任何担保。

Copyright (c) 2026 chibihuaigu
