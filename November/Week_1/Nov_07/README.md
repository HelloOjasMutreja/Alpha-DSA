# Day 07:  Recursion on arrays (echo of Oct Day 9) (Nov 07)

| # | Problem | Role | Approach | Time | Space | Edge case I missed |
|---|---------|------|----------|------|-------|--------------------|
| 1 | [Reverse String](reverse_string.py) | Primary | swap position i with n - 1 - i, then recurse on i + 1, and stop once the pointers meet or cross. | O(n) | On(n) | the stop condition didn't depend on i, so the recursion never ended. i=1 passed a constant instead of i + 1. The mirror position n - 1 was only right for i = 0. |
