from pathlib import Path


def load_puzzle(path: str) -> list[list[int]]:
    text = Path(path).read_text()
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]

    if len(lines) != 9:
        raise ValueError(f"行数が9ではありません: {len(lines)}")

    grid = []
    for i, line in enumerate(lines):
        if len(line) != 9:
            raise ValueError(f"{i+1}行目の長さが9ではありません: {line!r}")
        if not all(c.isdigit() for c in line):
            raise ValueError(f"{i+1}行目に数字以外が含まれます: {line!r}")
        grid.append([int(c) for c in line])

    return grid


def show(grid: list[list[int]]) -> None:
    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("------+-------+------")
        row = ""
        for c in range(9):
            if c % 3 == 0 and c != 0:
                row += "| "
            v = grid[r][c]
            row += f"{v if v != 0 else '.'} "
        print(row)


if __name__ == "__main__":
    puzzle = load_puzzle("puzzle/easy1.txt")
    show(puzzle)
