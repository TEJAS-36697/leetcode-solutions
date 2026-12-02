# Longest Substring Without Repeating Characters

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a string `s`, find the length of the **longest** **substring** without duplicate characters.

 

Original
Python3
**Example 1:**

```
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.

```

**Example 2:**

```
Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.

```

**Example 3:**

```
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.

```

 

**Constraints:**

- 0 <= s.length <= 105
- s consists of English letters, digits, symbols and spaces.

## Solution

**Language:** Python  
**Runtime:** 140 ms (beats 98.69%)  
**Memory:** 19.8 MB (beats 63.81%)  
**Submitted:** 2026-12-02T19:47:00.091Z  

```py
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}       
        best = left = 0   
        for i, c in enumerate(s):
            j = last.get(c, -1)
            if j >= left:
                left = j + 1
            last[c] = i
            if i - left + 1 > best:
                best = i - left + 1
        return best
```

---

[View on LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/)