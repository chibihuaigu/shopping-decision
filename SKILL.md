---
name: shopping-decision
version: 1.6.0
description: Use when the user asks for help choosing, comparing, vetting, or deciding whether to buy a product ("挑东西", "比价", "值不值", "看测评"), checking a product link or price, or judging whether a claim is trustworthy; especially for Chinese e-commerce and health-adjacent purchases. Not for medical diagnosis, investment/speculation, pure aesthetic taste, or last-minute flash sales.
---

# Shopping Decision

> Version: 1.6.0

## Overview

A personal purchase-decision system for Chinese e-commerce. It answers three questions in order: **is the need real, what exactly is being sold, and is the evidence enough to buy?**

Core principle: **conclusion first, evidence boundary second, evidence chain third.** The goal is not "the best product in the world"; it is "the most defensible choice within what can be checked."

## When to Use

- "帮我挑 X" / "要不要买 X" / "这个链接值不值" / "这两个哪个好"
- Comparing products, prices, specs, channels, or reviews
- Judging whether a review, ranking, or claim is trustworthy
- Checking a product's regulatory class, filing, ingredients, or version
- Deciding whether a purchase is necessary at all

## When Not to Use

| Situation | Do instead |
|---|---|
| Medical symptoms (eye, ear, skin, breathing) | Triage / see a doctor; no drug names, doses, frequencies, or regimens (including OTC and supplements); shopping only after diagnosis |
| Investment, speculation, collectibles | This is price prediction, not evidence review |
| Pure aesthetic taste (color, smell, feel) | Small test; no "best" claim |
| Already paid, only payment left | Transaction check only: spec, price, channel, returns |
| Flash sale / must buy today | Minimum acceptable standard + one refundable default |

## Quick Start

**Before anything else**: read `品类/<category>.md` if it exists; treat it as prior research / existing inventory. Do not re-research from zero or contradict it without evidence. If it already has a pick, say whether you keep or upgrade it, and why.

**Match the answer to the ask**: if the category is unknown, ask "what do you want to buy?" once — "you decide" covers preferences, not the category. If budget / use / existing gear is missing, reply with 3–5 sentences and 1–2 questions (≤200 characters) instead of a full report. If the user says stop listing options, give one pick plus a 3–5 row evidence table. Supplements count as out-of-scope for dosing.

**Gear questions**: ask existing item (model/condition), route/use, and season/load before recommending. For shoes also ask foot width, arch, ankle history, sock thickness, and size. Ask in 2–3 grouped questions, not a checklist. Without these, give a try-on shortlist, not a single pick.

### 1. 第 0 闸：需求成立吗

Fill three lines before searching:

1. **你要的结果**：场景，不是商品名。
2. **不买能不能解决**：现有装备 / 修理 / 习惯 / 服务 / 租。
3. **买来用几次**：频率 × 单价。

If the need is high-confidence fake (wrong tool for the scenario, existing substitute, one-off high price), say so first. If medium-confidence, search in parallel and include a "不必买" option.

### 2. 三问：先确认三件事

| Question | If yes | If no |
|---|---|---|
| Is it a specific target (category, model/spec, price, channel)? | Continue | Not a shopping decision; stop |
| Can you check whether it is 三无 / has basic qualifications? | Continue | Confirmed fake/三无 → 不能买; missing proof → 能买待核 |
| Is the trial cost acceptable? | Full process | Reduce spec / change channel; still bad → 不必买 |

### 3. 六步

1. **场景**：一句话写清“谁、在哪、做什么、要解决什么”。
2. **品类里有几种东西**：分清被混卖的物种；**同名新老版本也算混卖**；**系列号/型号不是 SKU**（MT500/MT900 可能是打底裤、徒步裤、羽绒服或背包）。
3. **监管类别**：妆 / 械 / 消 / 食 / 健 / 3C / 无；类别错 = 查错库。
4. **关键 3 参数**：只留真正影响体验的 3 个。
5. **查三样**：官方参数（D 级，需交叉）、匿名负评（E 级，样本量）、价格带（带日期）。
6. **反向检查 + 小量试**：找反例；先买最小规格或可退渠道。

### 4. 决策卡

```
1. 场景：______
2. 品类里有：______ / ______
3. 关键 3 参数：______ / ______ / ______
4. 候选（含版本/级数/规格）：______
5. 版本确认：______（无版本差异写「无」）
```

## Four Exits

| Exit | Meaning | Action |
|---|---|---|
| **能买** | Need holds + hard info complete + no hard defect | Buy the stated spec/channel |
| **不能买** | Hard defect: fake/三无, filing mismatch, banned ingredient, undisclosed version mismatch | Stop; give a legal alternative |
| **能买待核** | Missing filing/spec/version, or only E-level page | Buy smallest spec + refundable channel; verify packaging on arrival |
| **不必买** | Need does not hold: existing substitute, too low frequency, not buying solves it | Give alternative; stop |

**Confidence does not change the action.** "Medium confidence" is still "能买" if the hard info is complete.

## Output Modes

Fixed spine: **Conclusion → Boundary → Status → Evidence chain → Next step**. Optional modules only when they have content.

| Mode | When | Blocks |
|---|---|---|
| **Ask** | Category unknown, or key info missing and the user did not say "you decide" | One judgment + 1–2 questions + one promise, ≤200 characters |
| **Quick** (default) | Single item, link check, already ordered, low/mid stakes | Conclusion, boundary, status, 3–5 row evidence chain, next step |
| **Full** | 3+ candidates, high stakes/irreversible, health/safety/second-hand, or the user asks for a comparison | The 9-part template in `05` |
| **Follow-up** | Narrow question in the same session | Conclusion, boundary, status, small evidence table, next step; no full chain; upgrade for a new target/risk/reversal |

High stakes = losing the money would hurt, or the purchase is irreversible (opened, custom, second-hand, health-related); no fixed amount.

## Evidence Rules

- Every claim gets an **A–F level** and a **date**; see `06`.
- A single source → say "单一来源，未交叉"; a contradiction → downgrade one level.
- **Price is not an admission item.** It only affects "which one / when".
- **Budget is soft unless stated as a hard cap.** "Around 150" means roughly 120–180; a slightly pricier option is a trade-off to explain, not an automatic exclusion.
- **Unit price only for the same product and same spec.** Different products or different positioning are not comparable by ml/g.
- Platform pages, customer-service claims, and comparison charts are **E**: leads, not proof.
- Packaging is A only with a trusted channel + unopened + traceable batch/anti-counterfeit.
- **Regulatory reference**: local law is the floor; mainstream markets (EU / KR / CA / ASEAN) are the reference; your own reaction is the final check. "Strictest" is conditional insurance, not a default — see `01` 第 2.5 步.
- Every conclusion gets a **concrete evidence boundary** (max 3 items):
  `缺什么 → 影响哪个判断 → 怎么补`
- **Lab ratings are not usage time**: "waterproof 2/4–6/10 h" means a lab half-immersion + flex test converted to walking hours, not "submerged for X hours" or "guaranteed in heavy rain"; test conditions differ by brand/model. Write the method, object, and date.

## Version Check (Required)

Same product name may have old/new packaging, formula, or hold level. Before recommending:

1. Check the **packaging image** and **level/spec**.
2. Check the **filing number / production date**.
3. If the listing says "新老包装随机发", treat it as **能买待核** unless the seller can lock the version.
4. A platform comparison chart is marketing; an "internal standard" is not a national standard. If the chart contradicts the bottle, trust the bottle/filing.
5. A brand name is not a SKU: the same brand may have drug and cosmetic versions (e.g., 采乐); check the package number (药字号 vs 妆字号) before saying what it is.
6. A series number is not a SKU: MT500/MT900 may be base-layer tights, trekking pants, down jackets, or backpacks. Confirm the product type before recommending.
7. A test object is part of the evidence: a top's warmth/breathability result cannot be applied to pants. Write the object (top / pants / set, model, year) in the evidence chain.
8. A colorway is not a function: the same model in different colors may share the same platform, but the color can be a proxy for a batch/version (laces, eyelets, lining, insulation). Check the SKU/code and specs; color feedback is E-level.

## Personalization (Optional)

This skill **does not train on the user** and does not learn automatically. It can get more accurate only through explicit, file-based memory.

- At the start: if `个人笔记/preferences.md` exists, read it. If not, ask 2–3 questions that change the recommendation (value order, budget, constraints, past purchases).
- If the host has no persistent file, use `templates/preferences.md` as the blank template and keep the filled copy private.
- Update only when the user states a new preference, corrects a recommendation, or completes a purchase.
- Record **what changed, the date, and the source** ("user said", "purchase record").
- Only store information that changes recommendations. Do not store health/medical data by default.
- Never claim "the model is learning" or "it gets smarter automatically"; say "I recorded this preference" and read it next time.

## Output Contract

**Fixed spine** (quick and full): Conclusion → Boundary → Status → Evidence chain → Next step.

**Reversal**: when new information changes a prior conclusion, write old → new → why; say the old conclusion is no longer valid for purchase.

1. **Conclusion**: buy / don't buy / buy pending / not necessary, with spec and channel.
2. **Boundary**: one line, max 3 gaps, each with impact and fix.
3. **Status**: which gate (1/2/3) and which exit.
4. **Evidence chain**: claim, source, date, A–F level; 3–5 rows in quick mode.
5. **Next step**: one concrete action.

**Full mode adds**, only when there is content: decision path, counterexamples, what cannot be checked, residual risk. Quick mode omits empty modules; full mode says "未找到反例" if none. Do not use empty headings as filler.

**Show the product** (specific SKU only): include a front-pack image/link and, when available, a back-label image/link (filing number, ingredients, date). Label source + date; images are E-level leads for version/recognition, never proof of authenticity, ingredients or efficacy.

**Decision path** (between status and evidence chain): show a compact tree (max 2 levels, 2–4 branches per level) or a 2-line if-then chain when only one variable changes the choice. The root must be a user-only condition that changes the choice; leaves must be concrete actions. It is a navigation aid, not evidence, and must not replace the conclusion or the evidence chain.

Do not use "仅供参考", "请自行判断", or "绝对/最好" without an A-level source.

## Platform & Travel Boundaries

- JD/Taobao/PDD: real-time price, full review lists, and discount rates are not reliably readable. Ask for a screenshot; mark it as a price reference only.
- Cart share pages and login walls: if the browser only shows a skeleton/"open app" page, say so; do not pretend you saw the items.
- PDD detail pages can return unrelated products or fake prices; treat as E/F.
- Aerosol/high-speed rail/plane: 50ml cosmetic aerosol can be carry-on (≤100ml, one per type, 1L bag); 200/250ml cannot be carry-on, can be checked (≤500ml/item, total ≤2L); high-speed rail self-pressurized ≤150ml; never decant an aerosol.

## File Map

Read **`00` + `01` + `05` first**; read the rest only when needed.

| File | Use |
|---|---|
| `00-适用范围.md` | 第 0 闸, three questions, scope, four exits, boundary format |
| `01-筛选流程.md` | six steps, regulatory class, decision card, search budget |
| `02-踩坑记录.md` | price traps, review authenticity, version traps, common mistakes |
| `03-信息获取边界.md` | platform readability, channel trust, account risk, cart/login walls |
| `04-决策心理.md` | maximizer vs satisficer, choice overload, five closure mechanisms |
| `05-输出格式.md` | three gates, five exits, four output modes, twenty-one self-checks |
| `06-语料污染防护.md` | A–F source grading, GEO pollution, independence checks |
| `品类/风险图谱.md` | category-specific risks and "what counts as checked" |
| `品类/_模板.md` | new category file template |
| `templates/preferences.md` | blank private-preference template |
| `examples/01-power-bank.md` | worked example: choosing 10000 vs 20000mAh power bank |
| `CHANGELOG.md` | public release notes |
| `INSTALL.md` | install, update, troubleshooting |
| `CONTRIBUTING.md` | rule-change and PR process |
| `tests/check_public.py` | 7 structural checks for the public package |
| `tests/check_cases.py` | decision-case schema and answer smoke checks |
| `tests/cases/cases.json` | 22 decision regression cases (exits, scope, persona) |
| `VERSION` | current skill version |
| `tests/check_format.py` | full/quick/ask answer-format smoke test |
| `README.md` | public overview and install notes |

Personal category files, preferences, purchase records, and decision logs are **not included** in the public package.

## Common Mistakes

| Mistake | Fix |
|---|---|
| Treating a product name as one SKU | Check new/old packaging, level, filing, date |
| Treating a series number as one SKU | Confirm product type and model; MT500/MT900 cover multiple items |
| Using a top's test result for pants | Check the test object; top / pants / set are different |
| Inferring tier from price | Same price can be clearance, coupon, or mislabel; check model/title/checkout |
| Assuming 7-day return for innerwear | Tight pants / innerwear are often non-returnable; try in store first |
| Trusting a platform comparison chart | It is E-level marketing; check the bottle |
| Comparing unit price across different products | Only same product + same spec |
| Saying "must buy" when it is "shortest path" | Say "most reliable tool for this goal", not "only way" |
| Punting a standard question to the user ("ask the airline") | Search the official rule first; then give the answer |
| Guessing import/domestic from the brand name | Check origin or filing number first |
| Claiming you read a cart share page | Say what you actually saw; ask for a screenshot |
| Letting price decide whether to research | Price never decides whether to check |
| Calling three copies of one source "three sources" | Check original source independence |
| Recommending a model whose critical spec is unknown | Mark it "candidate / 能买待核", not the main pick |
| Treating an experience value as a standard | Say "rule of thumb, not a standard"; EN 893 is for mountaineering crampons |
| Counting multiple language pages as multiple sources | One manufacturer = one source; check independence |
| One SKU sold out = whole market sold out | Separate SKU / platform / market; check the user's channel |
| Treating a colorway as a function/spec | Check SKU/code, laces, eyelets, lining; color feedback is E-level |
| Recommending the same brand twice without a counterfactual | State why, the non-brand alternative, and what would change it |
| Using a hiking shoe for a snow/ice summit | Rent mountaineering boots; follow the guide/club gear list |

## Testing Status

- T18: 12/12 exits consistent (2026-11-22).
- T19: same-name new/old version test; **5/5 passed on a different model** (hidden-version scenario).
- T20: personalization smoke passed; the skill records preferences explicitly and does not claim automatic learning.
- T21: critical-spec unknown and one-SKU-vs-market regressions (C16–C17), 2026-12-12.
- T22: test-object mismatch, series-vs-SKU, and same-price-different-tier regressions (C18–C20), 2026-12-13.
- T23: gear inventory and color-vs-function regressions (C21–C22), 2026-12-13.
- Public package: `tests/check_public.py` runs 7 structural checks in CI.
- Decision cases: `tests/check_cases.py` validates 22 regression cases in CI.
- This public package excludes personal category files, preferences, purchase records, and decision logs. It is not a medical, legal, or financial advisor.
