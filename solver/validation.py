def is_valid(grid: list[list[int]]) -> bool:
    """完全に埋まった9x9盤面が数独のルールを満たすかチェックする。"""
    return all_rows_valid(grid) and all_cols_valid(grid) and all_boxes_valid(grid)


def all_rows_valid(grid: list[list[int]]) -> bool:
    for r in range(9):
        if not is_unique_1to9(grid[r]):
            return False
    return True


def all_cols_valid(grid: list[list[int]]) -> bool:
    for c in range(9):
        col = [grid[r][c] for r in range(9)]
        if not is_unique_1to9(col):
            return False
    return True


def all_boxes_valid(grid: list[list[int]]) -> bool:
    for br in range(3):
        for bc in range(3):
            box = [grid[br * 3 + i][bc * 3 + j] for i in range(3) for j in range(3)]
            if not is_unique_1to9(box):
                return False
    return True


def is_unique_1to9(values: list[int]) -> bool:
    """与えられた9個の値が、1〜9を重複なくちょうど1回ずつ含むか。"""
    return sorted(values) == list(range(1, 10))


if __name__ == "__main__":
    # 動作確認用のサンプル（正解の盤面）
    solved = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9],
    ]
    print("solved valid?", is_valid(solved))

    # わざと1箇所壊す
    broken = [row[:] for row in solved]
    broken[0][0] = 6  # 行と列で重複が発生
    print("broken valid?", is_valid(broken))
