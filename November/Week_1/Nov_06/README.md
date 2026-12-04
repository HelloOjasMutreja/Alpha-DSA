# Day 06: Recursive row build + list ops (Nov 06)

| # | Problem | Role | Approach | Time | Space | Edge case I missed |
|---|---------|------|----------|------|-------|--------------------|
| 1 | [Pascal's Triangle](pascals_triangle.py) | Primary | start each row as all 1s, then fill the middle by adding the two neighbours from the previous row. | O(n^2) | O(n^2) | (1, i) as a tuple instead of a range, and the range end being i - 1 so the last 1 isn't overwritten. |