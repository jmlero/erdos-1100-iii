# Erdős Problem #1100 (iii): research log

## Problem choice

- The user first suggested #1032. It is already settled: Ethan Yang (with Codex) gave a negative answer, formalised in Lean and marked VERIFIED on erdosproblemaday.com on 2026-12-26. It also has an n/log n threshold claim. Per the brief, I moved to another problem.
- I chose **#1100, part (iii)**. Statement (Formal Conjectures `erdos_1100.parts.iii`): let g(k) = max τ⊥(n) over squarefree n with ω(n) = k, where τ⊥(n) counts the consecutive divisors d_i < d_{i+1} of n with gcd 1. Determine the growth of g(k), up to Θ.
- Why this one: the question is crisp, a computer can check it, and the open part is a single number (the exponential base).

## Known results (sources I opened)

- Erdős–Simonovits [Er81h]: (√2+o(1))^k < g(k) < (2−c)^k. The proof was announced but never published.
- Erdős–Tenenbaum 1989, Thm 1: g(k) ≤ 3·(3·2^{-2/3})^k ≈ 3·1.8899^k.
- Chevyrev, Searles, Slinko, arXiv:1103.3938 (2011): a representable comparative-probability order on n atoms has up to F_{n+1} *flippable pairs*. They conjecture this is the maximum (Searles' conjecture) and prove an upper bound of 1.7087^n.
- A flippable pair is a special *critical pair* (Fishburn): two adjacent disjoint sets. τ⊥(n) is exactly the number of critical pairs of the order of subset sums of (log p_i). So g(k) ≥ m(k) ≥ F_{k+1}. The forum (S. Korsky, 2026-07-30) already noted that this gives the φ^k lower bound.
- erdosproblemaday reader submissions:
  - javiergp (2026-12-24): exact g(1..7) = 1, 2, 4, 7, 13, 22, 38 with certificates; LP-dual upper constants; lower bounds for k = 8..14.
  - D. Balsa (2026-12-26): g(9..14) ≥ 97, 155, 238, 378, 556, 847.
- Zenodo (2026): g(k) ≥ F_{k+1} + k − 2 (Fibonacci lower bound).

**Gap: φ ≈ 1.618 ≤ base ≤ 1.8899.**

## Reformulation used throughout

Primes can approximate any generic positive real vector of logarithms (by the PNT). So g(k) is the maximum, over generic positive reals x_1..x_k, of the number of consecutive pairs (S, T) in the subset-sum order with S ∩ T = ∅. Write U for the complement of S ∪ T.

Three injections give the Erdős–Tenenbaum bound: the pair is determined by S, by T, and by S ∪ T. (Within S ∪ T, the pair is the central pair, and two different central pairs would overlap at s(W)/2.) One of |S|, |T|, |U| is at most k/3, which gives 3·Σ_{j≤k/3} C(k, j).

## Experiments (numerical evidence, not proofs)

Code: `search.py` (annealing over real weights with an O(2^k) merge update), `level.py` (single size level), `css.py`, `specials.py`, `extend.py`, `budget.py`.

1. Best values found, k = 7..14: 38, 62, 100, 160, 255, 396, 592, 906. Every published lower bound for k = 9..14 is beaten; exact prime witnesses are in `witnesses.json`, checked by `verify.py`.
2. **Exact-formula pattern.** For k = 7..11 the best values found equal F_{k+2} + C(k−4, 2) + 1 exactly (38, 62, 100, 160, 255). k = 7 is the certified exact value. Searches at k ≥ 12 fall short of the formula (406, 647, ...), which looks like search weakness. Status: conjecture, under test (see the long runs).
3. Every structured family I tried has base φ:
   - CSS order (2, 4, ..., 2^n, q_n): τ⊥ = F_{k+1} + k − 3 exactly for k = 4..21 (computed).
   - Powers of 2 plus two special elements: about 0.93·φ^k.
   - Random weights, φ^i weights, lexicographic power-sum weights, greedy insertion: all ≤ φ^k.
4. Size profile of the critical pairs in the optima: |S| ≈ |T| ≈ 0.28k, |U| ≈ 0.44k. This is the Fibonacci regime: max_a C(k−a, a) is attained at a = k(5−√5)/10.

## Failed attempts (kept so they are not repeated)

- **CSS adjacency budget for critical pairs.** If Σ_pairs 2^{|U|} ≤ 2^k held for critical pairs (as it does for flippable pairs), combining it with the three injections would give g(k) ≤ 1.7087^{k+o(k)}. It is FALSE. The ratio grows exponentially: about 12× at k = 14 (`budget.py`).
- **Local-to-global inequality.** Σ_p 2^{|U_p|} ≤ Σ_{V ⊆ [k]} τ(V) ≤ Σ_v C(k, v) g(v) is true but trivial. It never binds at |S| = |T| = |U| = k/3, so it gives no improvement.
- **Power-sum / B_h idea for a lower bound above φ.** Two m-sets with equal power sums p_1..p_{m−1} are disjoint (Newton). Turning this into exponentially many coincidences at level m ≈ αk needs near-perfect B_{m−1} sets with m−1 linear in k. Those are ruled out by the concentration of subset sums, so it gives nothing.
- **Recursive extension** (double the weights, insert an odd element): base ≈ 1.55.
- **Integer weights ≤ 13:** far below the optimum.

## Barrier

An upper bound g(k) ≤ φ^{k+o(k)}, the answer the evidence suggests, would imply m(k) ≤ φ^{k+o(k)}. That is the asymptotic form of Searles' conjecture on flippable pairs, open since 2007; the best known bound there is 1.7087^n. Any new upper bound for g below 1.7087 would also improve the CSS bound. So settling (iii) is at least as hard as the asymptotic Searles conjecture.

## Next concrete step

- Finish the long runs at k = 8 (does anything beat 62?) and k = 12 (is 406 reachable?).
- Then generate prime witnesses for every record, run `verify.py`, and send the package for adversarial review.

## Update: long runs finished

- k = 8: 24 runs, max 62 (17 of them reach it). Nothing above the formula.
- k = 12: 14 runs (6–8·10^6 steps), max 406 = formula, reached once. Others 378–404.
- k = 13: 6 runs (10^7 steps), max 635 (formula 647). k = 14: 4 runs, max 945 (formula 1033).
- No run at any k exceeded F_{k+2} + C(k−4,2) + 1.
- All records have prime witnesses in witnesses.json, checked by verify.py.

Next step: adversarial review by a subagent, then publication.

## Major update (27 Dec 2026, afternoon): literature check changed the picture

A wider search of GitHub and Zenodo found work I had missed:

- **osvo/erdos-1100-growth** (J. C. Osorio Oviedo, 27 Dec 2026). Claims, with certificates:
  - g(k)^{1/k} → γ, with γ = sup_k h(k)^{1/k}, where h is a supermultiplicative finite "fixed shift" optimisation;
  - upper bound γ < 1.84546;
  - **lower bound γ ≥ 1.6382603484 > φ**, from blocks of 6 weights with redundant digits plus an exact counting automaton (their Proposition 2).
- **iivvannn/erdos-1100-lower-bounds** (22 Dec): g(9) ≥ 101, g(10) ≥ 164, g(11) ≥ 247, g(13) ≥ 634. I checked these with my verify.py.
- Foundation-0/math0 claims g(8) = 62 exactly. farilyaz claims g(12) ≥ 405. Mandrilsquad1441 claims g(14) ≥ 1020 and values up to k = 17.

Consequences:

- **My conjecture g(k) = F_{k+2} + C(k−4,2) + 1 is FALSE**: g(9) ≥ 101 > 100 and g(10) ≥ 164 > 160 (witnesses verified). My annealing had been stuck at 100 and 160 across many runs, so the agreement at k = 8..12 was an artefact of the search.
- If osvo is right, the base is not φ, so the "barrier" section (which assumed φ) is moot.
- Records of mine that still stand: g(11) ≥ 255 (vs 247), g(12) ≥ 406 (vs 405), g(13) ≥ 635 (vs 634). These are marginal.

## New line: search inside osvo's block framework

- `automaton.py` is an independent implementation of their counting rule. It reproduces their matrix, the counts 13, 251, 4853, 93823 and β = 1.6382603484.
- `brute_blocks.py` counts eligible starts by brute force. It agrees with the automaton on 150 random parameter sets (m ≤ 3). This is evidence that the rule is exact beyond their single example.
- `blocksearch.py` (random) reaches 1.6216 at b = 5. `blocklocal.py` (annealing from their block and from doubling variants) is running.
- Doubling structures: b = 8, w = (1,2,3,6,...,96), L = 192, d = 64 gives 1.63648 < β.

## Block search result

fastauto.py, 18,752,080 evaluations (b = 6..9, structured complete w, z signed powers of two): best is exactly β = 1.6382603484, reached by several z. blocklocal.py annealing from b = 5..8 starts: no improvement.

## Adversarial review (27 Dec 2026)

An independent subagent got the README claims without a verdict. It wrote its own checks: exact witness counts, trial division for primality, its own automaton and its own brute force on 300 more systems. It found **no blocking objections**. It confirmed all witness values, the automaton numbers, the refutation and the budget ratios.

Minor objections and how they were resolved:
- verify.py accepted an empty list, and its negative control was nearly vacuous. Fixed: an empty input now fails, and the checker must reject a wrong count, a composite and a repeated prime.
- Osorio Oviedo's check.py already compares the automaton with a brute force. The README now says so.
- "Beating β needs a different construction" overreached. It is now limited to the searched family.
- brute_blocks.py now also checks m = 3 on the published block (4853).
- Attributions fixed: farilyaz/MathProofs cited directly; 1020 credited to Mandrilsquad1441; existence of the limit credited to Osorio Oviedo.
- Wording: "recovers" the ET base; "at most" 1.7087; "max over 300 skewed samples"; Bertrand instead of the PNT; the unverifiable "(Fishburn, Maclagan)" removed; the uncited Erdős–Hall reference removed; formula values at k = 13 and 14 disclosed.

## Status and next step

Published as a partial result: new finite bounds g(11) ≥ 255, g(12) ≥ 406, g(13) ≥ 635, an independent automaton check, and two refuted routes. Part (iii) remains open between 1.63826 and 1.84546.

Next concrete step: let ties be decided across neighbouring blocks (a wider automaton state), or search z beyond signed powers of two, to try to beat β.

## Submission attempt (27 Dec 2026)

The erdosproblemaday.com/submit form was filled in (problem 1100, partial result, repo link, summary, AI disclosure, name, email, consent to publish). Sending it was refused with "We're over the daily intake cap". Nothing was submitted. Retry the form on another day.
