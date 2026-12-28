# LeetCode 1866 – Rearrange Sticks
## An Independent Mathematical Investigation

### Overview

This repository documents my independent mathematical investigation and Python implementation of LeetCode Problem 1866 – Rearrange Sticks.

Rather than immediately applying an existing algorithm, I spent more than five days investigating the numerical behaviour of the problem, identifying mathematical patterns, developing formulas, and testing different approaches.

My objective was to understand the mathematical structure behind the problem and derive a computational solution through independent reasoning.

### Problem

Given `n` sticks of different heights, determine the number of permutations in which exactly `k` sticks are visible when viewed from the left.

A stick is visible if no taller stick appears before it.

The result is calculated modulo `10^9 + 7`.

**Original problem:** [LeetCode 1866 – Rearrange Sticks](https://leetcode.com/problems/number-of-ways-to-rearrange-sticks-with-k-sticks-visible/)

### Mathematical Investigation

My investigation involved:

1. Calculating different numerical cases.
2. Identifying how the results change with `n` and `k`.
3. Exploring factorial and permutation relationships.
4. Developing mathematical expressions and summations.
5. Testing formulas against different input values.
6. Refining the expressions when inconsistencies appeared.
7. Translating the resulting mathematical relationships into Python.

### Original Approach

My original implementation uses factorial-based calculations, special cases, nested summations, and recursive decomposition.

The intention was to derive the solution mathematically rather than directly implement a standard algorithm.

See `original_solution.py` for the original implementation.

### Algorithmic Development

The mathematical investigation also provides a foundation for studying recurrence relations and their relationship to efficient dynamic programming.

The optimized implementation is maintained separately so that the original mathematical work remains preserved.

### Repository Structure

```text
rearrange-sticks-mathematical-investigation/
│
├── README.md
├── original_solution.py
├── optimized_solution.py
├── mathematical_derivation/
│   ├── notebook_pages.pdf
│   └── final_derivation.md
│
└── experiments/
    └── test_cases.py
```

### Key Interests Demonstrated

- Mathematical problem solving
- Combinatorics
- Factorials and permutations
- Mathematical pattern identification
- Summation and recurrence relations
- Python programming
- Algorithm design and optimization
- Computational mathematics

### Personal Note

This work represents my effort to approach computational problems through mathematical reasoning.

I believe understanding why a mathematical relationship works is as important as implementing an algorithm that produces the correct answer.

The original derivation and experiments are being preserved to document the complete problem-solving process.

---

**Author:** Satya Durga Rao Peethani

**Language:** Python

**Problem:** LeetCode 1866 – Rearrange Sticks
