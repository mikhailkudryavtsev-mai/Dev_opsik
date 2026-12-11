def minefield(rows, cols, mines) -> list[list[str]]:
    field = [["."] * cols for _ in range(rows)]
    for row, col in mines:
        field[row][col] = "*"
    return field


if __name__ == "__main__":
    broken = [["."] * 3] * 2
    broken[0][1] = "*"
    print(broken)

    assert minefield(2, 3, [(0, 1)]) == [[".", "*", "."], [".", ".", "."]]
    assert minefield(0, 3, []) == []
    assert minefield(2, 0, []) == [[], []]
    assert minefield(2, 2, [(1, 1), (1, 1)]) == [[".", "."], [".", "*"]]
    result = minefield(2, 2, [])
    result[0][0] = "*"
    assert result[1][0] == "."
    mines = [(0, 0)]
    minefield(1, 1, mines)
    assert mines == [(0, 0)]
