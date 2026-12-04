# Day 06: Recursive row build + list ops (Nov 06)

| # | Problem | Role | Approach | Time | Space | Edge case I missed |
|---|---------|------|----------|------|-------|--------------------|
| 1 | [Pascal's Triangle](pascals_triangle.py) | Primary | start each row as all 1s, then fill the middle by adding the two neighbours from the previous row. | O(n^2) | O(n^2) | (1, i) as a tuple instead of a range, and the range end being i - 1 so the last 1 isn't overwritten. |
| 2 | [Pascal's Triangle II](var_1_pascals_triangle_II.py) | Variant 1 | Same row-building, for rowIndex + 1 rows, returning the last one. First version hard-coded 34 rows (1 ms, beat 15.72%). Changed to n = rowIndex + 1 (0 ms, beat 100%). | O(r^2) | O(r^2) | Keeping only the previous row makes it O(r). rowIndex starts at 0, so row 0 is the first row and you need rowIndex + 1 rows. Hard-coding the maximum made every input do the maximum work. Idea noted: C(r, j+1) = C(r, j) × (r-j) / (j+1) gives O(r) time. |