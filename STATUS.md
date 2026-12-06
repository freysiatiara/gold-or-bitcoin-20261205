# Gold or Bitcoin — v2 STATUS

Competition: u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223
(Gold or Bitcoin: One Line, One Year Out; winner-take-all, only #1 pays $2;
deadline 2026-12-06T16:15:00Z / 23:15 WIB; Force_Last; 3 blind rounds).

## Live verification (2026-12-06 ~17:10 WIB, via mfget.sh)

- entryFeeUsd: null (free); acceptingSubmissions: true; status: open.
- v1 01a24733-4473-71bf-91bc-2a817b13a098: R1 #1,129 (0.539587, field 2,909),
  R2 #3,307 (0.539587, field 5,091) — NOT in the paid zone. Final round
  2026-12-06T16:15:00Z. final-entry: open, final_pick null.

## v1 (fallback)

Bitcoin: ETF inflows and corporate treasuries absorb the tiny post-halving
supply while gold faces a real-yield headwind if rates stay high. (140 chars)

## 15 fresh candidates (all <= 140 chars, all distinct from v1 and each other)

1. Gold: central banks bought roughly 1,000 tonnes a year for three straight years, and no central bank ever sells gold to meet a margin call. (139)
2. Gold: US debt past $38 trillion, interest eating the budget — debasement is policy, and gold reprices first: it is nobody's liability. (134)
3. Gold: mine supply is flat near 3,600 tonnes a year with no new mega-deposit in a decade, while central banks and ETFs keep buying every dip. (140)
4. Gold: when stocks and bonds fall together, gold is the only major asset with no counterparty, no earnings to miss and no code to break. (135)
5. Gold: Bitcoin lost 70% three times in a decade and needed a new story each time; gold's worst year in a decade was about minus 10%. (131)
6. Gold: real yields fall as the Fed cuts into a widening deficit, and gold is the one reserve no government can print, freeze or default on. (138)
7. Gold: a 5% weight costs almost nothing in yield near zero real rates, and it pays off exactly when everything else fails. (121)
8. Bitcoin: only 450 new coins a day meet ETF demand that bought ten times that in 2025 — the supply shock is arithmetic, not hype. (128)
9. Bitcoin: the halving cut new supply in half while Wall Street now sells it inside every 401(k); scarcity finally has a distribution channel. (140)
10. Bitcoin: gold is $30 trillion growing 1.5% a year from mining; Bitcoin is $2 trillion, fixed supply — the same dollar moves it far further. (139)
11. Bitcoin: one sovereign fund adding 1% turns $2 trillion into $3 trillion; gold would need $300 billion of flows for the same move. (130)
12. Bitcoin: the US holds a strategic reserve and banks may custody it — the asset once called unbankable is now on the Fed's own agenda. (133)
13. Bitcoin: gold returns 8% in a good year; Bitcoin's worst years still leave it the decade's best asset — asymmetry favours the volatile one. (139)
14. Bitcoin: every crash was followed by a higher high because supply never changes; gold's supply grows yearly, Bitcoin's never will. (130)
15. Gold: Bitcoin needs the grid, exchanges and a bull market to hold value; gold held value through every war, default and currency collapse. (138)

## Pairwise tournament vs v1 (judge brief criteria, in order)

- Beat v1: C1 (hair — margin-call angle, no hedge), C2 (margin 2 — debasement
  is policy), C4 (hair — no-counterparty store-of-value case), C6 (margin 2 —
  directly answers v1's conditional real-yield headwind), C8 (margin 2 — same
  theme as v1 but with hard numbers, no "if"), C9 (hair — 401(k) distribution
  angle), C10 (margin 2-3 — market-cap elasticity, quantitative), C11
  (margin 2 — vivid sovereign-flow scaling), C13 (hair — decade-performance
  asymmetry).
- Lost to v1: C3 (hair — one-sided, "buying every dip" weak), C5 (margin 2-3
  — attack line, ignores gold's own risk), C7 (margin 2-3 — portfolio-advice
  framing, slogan-ish), C12 (hair — legitimacy, weak price link), C14
  (margin 1-2 — chart slogan), C15 (margin 2 — attack line, no gold risk
  faced).
- Among winners: C10 vs C11 → C11 hair; C10 vs C8 → C8 hair; C8 vs C11 →
  C8 margin 1-2 (observed 2025 flows beat hypothetical flows).
- Tournament winner: C8. Finalists for panel: C8, C10, C11.

## Multi-model panel (finalists X=C8, Y=C10, Z=C11; prompt dated 2026-12-06)

- Ernie 5.5 Flash (OpenRouter): Y, margin 3 — fresher market-cap elasticity
  angle; X rides the recycled "supply shock" slogan; Z's flow math muddled.
- Nemotron 3.5 Super VL (OpenRouter, crowllm gateway 503 down): X, margin 2 —
  post-halving issuance vs ETF flow is the concrete case-specific angle; Y
  recycles generic smaller-cap logic; Z's math incoherent.
- Particle-1 (OpenRouter): X, margin 3 — most concrete supply/demand
  arithmetic; Y and Z lean on market-cap elasticity / shaky flow math.
- hcnsec step-5 / glm-5.3: UNAVAILABLE — gateway 503 on every call (3 tries);
  crowllm: 503 on every call (3 tries); Gemma-4-31B: 429 rate-limited (2 tries).
- Majority: X 2-1. Winner = C8.

## Submitted v2 line (128 chars, 130 bytes, single line, no newline)

Bitcoin: only 450 new coins a day meet ETF demand that bought ten times that in 2025 — the supply shock is arithmetic, not hype.

## Verification

- main.py run locally (ENTRY_OUTPUT) + from cwd /: byte-identical, 130 bytes,
  mode 0644, single line, no trailing newline.
- Repo: freysiatiara/gold-or-bitcoin-20261205 (reused — gh repo create for a
  new repo hit GitHub rate-limit "too many repositories, too quickly").
- Preflight: see receipt. Kit check + submit: see receipt.
