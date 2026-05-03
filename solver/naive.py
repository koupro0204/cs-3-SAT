from puzzle import load_puzzle
from validation import is_valid
import time


def souatari(solution):
    zero_index_list = []
    r = 0
    for row in solution:
        c = 0
        for cell in row:
            if cell == 0:
                zero_index_list.append((r, c))
            c += 1
        r += 1
    zero_len = len(zero_index_list)

    while True:
        if is_valid(solution):
            break
        right_index = 1
        while True:
            zi = zero_index_list[0 - right_index]
            solution[zi[0]][zi[1]] += 1
            if solution[zi[0]][zi[1]] <= 9:
                break
            solution[zi[0]][zi[1]] = 1
            right_index += 1
            if zero_len + 1 == right_index:
                return solution

    return solution


if __name__ == "__main__":
    p_list = [2, 4, 8]
    for i in p_list:
        puzzle = load_puzzle(f"puzzle/easy_{i}.txt")
        start = time.time()
        answer = souatari(puzzle)
        end = time.time()
        print(f"0が{i}個の解答時間：{end-start}")
        # print(answer)
