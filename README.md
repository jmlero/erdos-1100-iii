# Erdős Problem #1100 (iii): three new finite lower bounds, an independent check of the 1.63826 block automaton, and two refuted routes

Jose M. Molero, with Claude (Anthropic). 27 December 2026.

**Problem** ([erdosproblems.com/1100](https://www.erdosproblems.com/1100), Formal Conjectures `erdos_1100.parts.iii`). For n with divisors 1 = d_1 < ... < d_τ(n) = n, let τ⊥(n) count the indices i with gcd(d_i, d_{i+1}) = 1. Let g(k) be the maximum of τ⊥(n) over squarefree n with ω(n) = k. Part (iii) asks for the growth of g(k).

**This repository does not settle part (iii).** The exponential base is still open. J. C. Osorio Oviedo proved that γ = lim g(k)^{1/k} exists and that 1.63826 < γ < 1.84546 ([osvo/erdos-1100-growth](https://github.com/osvo/erdos-1100-growth), notes of 27 Dec 2026). These are the best bounds we know of.

What this repository contributes:

1. **Three new finite lower bounds**, rigorous and checked with exact integers from explicit primes: g(11) ≥ 255, g(12) ≥ 406, g(13) ≥ 635.
2. **An independent check of the automaton** in Osorio Oviedo's "Redundant digits" note, which gives the current best lower base β = 1.6382603484.
   - A from-scratch reimplementation of the counting rule reproduces the transfer matrix, the counts and β.
   - A brute-force count of eligible starts agrees with the automaton on 150 random block systems. This repeats, with new code and random systems, a comparison the note's own check.py already makes.
   - A restricted search (about 1.9·10^7 systems, block lengths 6 to 9, secondary weights signed powers of two) found none above β.
3. **Two refuted routes.**
   - The adjacency-budget inequality behind the 1.7087^n bound for flippable pairs fails for the pairs counted by τ⊥.
   - The formula g(k) = F_{k+2} + C(k−4, 2) + 1 fit our own search data for k = 7 to 12. It is false: Iván Fuentes' witnesses give g(9) ≥ 101 and g(10) ≥ 164.

## 1. Reformulation

Write n = p_1⋯p_k and x_i = log p_i. Divisors correspond to subsets of [k], ordered by Σ_{i∈S} x_i. Two neighbours are coprime exactly when their subsets are disjoint. Choosing primes near e^{T x_i} (Bertrand's postulate is enough), g(k) is the largest number of disjoint neighbours over positive real weights with distinct subset sums.

The *flippable pairs* of representable comparative probability orders studied by Chevyrev, Searles and Slinko (arXiv:1103.3938) are disjoint neighbours, so their construction gives g(k) ≥ F_{k+1}.

## 2. New finite lower bounds

`witnesses.json` gives k distinct primes for each listed k. `verify.py` uses only the Python standard library. It:
- runs controls: known small values, agreement with a brute-force divisor count, and rejection of a wrong count, a composite and a repeated prime;
- proves primality with deterministic Miller–Rabin, valid below 3.3·10^24;
- sorts all 2^k divisors as exact integers and counts the coprime neighbours.

| k | best previous value we found | new |
|---|---|---|
| 11 | 247 (I. Fuentes, iivvannn/erdos-1100-lower-bounds) | **255** |
| 12 | 405 (farilyaz/MathProofs, conjectures/erdos-1100) | **406** |
| 13 | 634 (I. Fuentes) | **635** |

The file also has witnesses for g(8) ≥ 62, g(9) ≥ 100, g(10) ≥ 160 and g(14) ≥ 945. These do **not** improve the literature:
- Foundation-0/math0 claims g(8) = 62 exactly.
- g(9) ≥ 101 and g(10) ≥ 164 (Fuentes) and g(14) ≥ 1020 (Mandrilsquad1441) are already published.

A k = 7 control from javiergp is included.

How the witnesses were found:
- `search.py` runs simulated annealing on the real weights. Moving one weight merges two sorted lists, so each step costs O(2^k).
- `witness.py` converts the weights to primes.

The search method plays no role in checking the witnesses.

## 3. Independent check of the block automaton behind β = 1.63826

Osorio Oviedo's "Redundant digits and coprime adjacent divisors", Proposition 2, gives a finite-state rule that counts eligible starts. A block system has these parameters:
- b positive integer primary weights w whose subset sums cover every integer from 0 to Σw, and integer secondary weights z with distinct subset sums;
- a radix L and a shift digit d;
- the block repeated m times.

For w = (1,2,3,6,12,24), z = (2,1,4,−8,16,−32), L = 48 and d = 16, the rule gives a transfer matrix with Perron root 19.3329.... Hence g(k) ≫ 1.63826^k.

Osorio Oviedo's own highblocks/check.py already compares the rule with a brute force (the main block for m = 1 to 3, and three small systems). We repeated the check with new code written only from the statement in the note, and extended it to random systems:

- **`automaton.py`** implements the rule as stated in the Proposition. It reproduces:
  - the 4-state matrix [[12,1,1,7],[8,2,0,6],[7,1,1,4],[10,1,1,6]];
  - the counts 13, 251, 4853, 93823 for m = 1 to 4;
  - β = 1.6382603484.
- **`brute_blocks.py`** computes the eligible starts straight from the definition. It builds every subset of the m-block system: primary weights L^h w_i, secondary weights H^h z_i, shift d·(1+L+…+L^{m−1}). It agrees with the automaton on the published block for m = 1 to 3 (13, 251, 4853) and on all 150 random admissible systems tested (b = 3 to 6, m = 1 to 3).
- **`fastauto.py`** is a numba version used for search. It explored about 1.9·10^7 systems:
  - b = 6 to 9;
  - structured complete weights;
  - signed powers of two as secondary weights;
  - sampled L and d.

  The best value found is exactly β. Several secondary vectors reach it, but none goes above it.

This is evidence, not proof. It supports the rule's exactness on the cases tested. Within the family searched (structured w, signed powers of two for z, a few sampled L and d per block, b ≤ 9) no block beats β; wider families remain untested.

## 4. Two refuted routes

**Adjacency budget.**
- For flippable pairs, Chevyrev, Searles and Slinko use this fact: a pair (A, B) with |[k] \ (A∪B)| = r occupies 2^r adjacencies. Combined with an injection, this gives 1.7087^n.
- For τ⊥ pairs, S, T and S∪T each determine the pair. These three injections recover the Erdős–Tenenbaum base 3/2^{2/3} ≈ 1.8899.
- The budget inequality Σ 2^{|U|} ≤ 2^k would lower that to at most 1.7087^k. **It is false.** For our optimisers the ratio Σ 2^{|U|}/(2^k−1) is about 3 at k = 7 and 12.4 at k = 14. The largest ratio over 300 skewed random weight vectors grows roughly like 1.2^k (`budget.py`).

**An exact formula.**
- For k = 7 to 12, our best annealing values (38, 62, 100, 160, 255, 406) equal F_{k+2} + C(k−4,2) + 1.
- 24 runs at k = 8 and 14 runs at k = 12 never went above it. At k = 13 and 14 the formula (647, 1033) was already above our best values (635, 945).
- Fuentes' verified witnesses g(9) ≥ 101 and g(10) ≥ 164 refute it (`refutation.json`, checked by `verify.py`). The match came from plateaus in our search.

## Reproduce

```sh
python3 verify.py witnesses.json      # exact check of our witnesses (standard library only)
python3 verify.py refutation.json     # Fuentes' witnesses refuting the formula in Section 4
python3 -m venv .venv && .venv/bin/pip install numpy numba scipy
.venv/bin/python automaton.py         # reproduces the matrix, counts and beta
.venv/bin/python brute_blocks.py      # automaton vs brute force on 150 random systems
.venv/bin/python fastauto.py 1 60     # one minute of block search
.venv/bin/python search.py 12 6000000 202   # one annealing run for g(12)
.venv/bin/python budget.py            # the failed budget inequality
```

`RESEARCH.md` is the full log, including failed attempts.

## Disclosure

Claude (Anthropic model Opus 5.5, in Claude Code) produced the code, the computations and the text, directed by Jose M. Molero. An independent AI reviewer received the claims without a verdict and checked them adversarially before submission. No human peer review is claimed.

## References

- P. Erdős, G. Tenenbaum, J. Number Theory 31 (1989) 285–311.
- I. Chevyrev, D. Searles, A. Slinko, arXiv:1103.3938.
- J. C. Osorio Oviedo, osvo/erdos-1100-growth (notes of 27 Dec 2026).
- I. Fuentes, iivvannn/erdos-1100-lower-bounds (22 Dec 2026).
- farilyaz/MathProofs; javiergp/erdos-1100; Mandrilsquad1441/erdos-resultados; Foundation-0/math0.
