# Day 07:  Recursion on arrays (echo of Oct Day 9) (Nov 07)

| # | Problem | Role | Approach | Time | Space | Edge case I missed |
|---|---------|------|----------|------|-------|--------------------|
| 1 | [Reverse String](reverse_string.py) | Primary | swap position i with n - 1 - i, then recurse on i + 1, and stop once the pointers meet or cross. | O(n) | On(n) | the stop condition didn't depend on i, so the recursion never ended. i=1 passed a constant instead of i + 1. The mirror position n - 1 was only right for i = 0. |
| 2 | [Valid Palindrome](var_1_valid_palindrome.py) | Variant 1 | Clean first (lowercase, keep only letters and digits with .lower() and .isalnum()), then compare the two ends moving inward, recursively. Base case first: start >= end returns True. | O(n) | O(n) | My first version discarded the result of the recursive call (always returned True) and had no stop condition (IndexError on real palindromes). The base case must come before any indexing so the empty string works. |
