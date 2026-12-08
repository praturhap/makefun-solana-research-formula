# Candidates (scores 1-5 per criterion: C1 concrete, C2 named sources, C3 loop, C4 alerting, C5 resilience)

1. On-chain heavy (Helius only: TPS, mints, DEX vol, whale transfers) — 4/4/3/2/2 = 15. Weak alerting/resilience.
2. Sentiment heavy (LunarCrush, X, Reddit, LLM scoring) — 3/4/3/3/2 = 15. Sentiment alone is noisy, thin thresholds.
3. Dedup/escalation heavy (cooldowns, 2-signal rule, tiers) — 4/3/3/5/2 = 17. Few named sources.
4. Resilience heavy (cache, retry, budget, dead-man switch) — 4/3/3/3/5 = 18. Thin on signals.
5. Ultra-abbreviated — 4/4/4/4/3 = 19. Cryptic, risks reading as vague.
6. Weekly self-grading focus — 3/3/4/3/3 = 16. Daily loop underspecified.
7. Balanced (chosen, see main.py): schedule, 4 named sources/model, numeric thresholds, 2-source escalation, cooldown, routing, fallback, down-alert, Friday retune — 5/5/5/4/4 = 23.

Why 7 wins: it is the only one covering all five criteria with concrete numbers in 600 chars; others over-invest in one dimension and lose on the earlier, higher-weighted criteria.
