# Number of 1 Bits

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a positive integer `n`, write a function that returns the number of set bits in its binary representation (also known as the Hamming weight).

 

Original
Python3
**Example 1:**

**Input:** n = 11

**Output:** 3

**Explanation:**

The input binary string **1011** has a total of three set bits.

**Example 2:**

**Input:** n = 128

**Output:** 1

**Explanation:**

The input binary string **10000000** has a total of one set bit.

**Example 3:**

**Input:** n = 2147483645

**Output:** 30

**Explanation:**

The input binary string **1111111111111111111111111111101** has a total of thirty set bits.

 

**Constraints:**

- 1 <= n <= 231 - 1

 

**Follow up:** If this function is called many times, how would you optimize it?

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.7 MB (beats 10.50%)  
**Submitted:** 2026-12-06T17:54:22.257Z  

```py
class Solution:

    _T = [0] * (1 << 16)
    for _i in range(1, 1 << 16):
        _T[_i] = _T[_i >> 1] + (_i & 1)

    def hammingWeight(self, n: int) -> int:
        T = self._T
        return T[n & 0xFFFF] + T[n >> 16]    
```

---

[View on LeetCode](https://leetcode.com/problems/number-of-1-bits/)