class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []

        # 1. Pre-populate sets and collect empty cells
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    empty.append((r, c))
                else:
                    rows[r].add(val)
                    cols[c].add(val)
                    boxes[(r // 3) * 3 + (c // 3)].add(val)

        def backtrack(idx: int) -> bool:
            if idx == len(empty):
                return True

            # 2. MRV Heuristic: swap the empty cell with the fewest options to current idx
            best_i = idx
            min_options = 10
            for i in range(idx, len(empty)):
                r, c = empty[i]
                b = (r // 3) * 3 + (c // 3)
                # Count available digits
                options = 9 - len(rows[r] | cols[c] | boxes[b])
                if options < min_options:
                    min_options = options
                    best_i = i
                    if min_options <= 1:  # Can't beat 0 or 1 option
                        break

            # Dead end early exit
            if min_options == 0:
                return False

            # Swap chosen cell into current position
            empty[idx], empty[best_i] = empty[best_i], empty[idx]
            r, c = empty[idx]
            b = (r // 3) * 3 + (c // 3)

            # 3. Try valid digits in O(1) lookup time
            for dig in "123456789":
                if dig not in rows[r] and dig not in cols[c] and dig not in boxes[b]:
                    board[r][c] = dig
                    rows[r].add(dig)
                    cols[c].add(dig)
                    boxes[b].add(dig)

                    if backtrack(idx + 1):
                        return True

                    # Backtrack
                    board[r][c] = "."
                    rows[r].remove(dig)
                    cols[c].remove(dig)
                    boxes[b].remove(dig)

            # Restore swap order before backtracking further
            empty[idx], empty[best_i] = empty[best_i], empty[idx]
            return False

        backtrack(0)