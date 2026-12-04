input_dict = {
    "./test.txt": [0, 1],
    "./test2.txt": [0, 6],
    "./test3.txt": [91, 196],
    "./input.txt": [402, -1]
}
for file_name in ["./test.txt", "./test2.txt", "./test3.txt", "./input.txt"]:
    with open(file_name) as f:
        lines = f.readlines()
        forrest = [line.strip() for line in lines]
        total_flat_squares = 0
        total_slanted_squares = 0

        def check_flat_square(row, col, square_size) -> bool:
            if row + square_size >= len(forrest) or col + square_size >= len(forrest):
                return False
            return forrest[row][col] == '#' and \
                forrest[row + square_size][col] == '#' and \
                forrest[row + square_size][col + square_size] == '#' and \
                forrest[row][col + square_size] == '#'

        def check_slanted_squares(row, col, square_size) -> int:
            slanted_squares_count = 0
            for slant_amount in range(square_size):
                if row + square_size - slant_amount >= len(forrest) or \
                    col + square_size >= len(forrest) or \
                    row - slant_amount < 0:
                    continue
                if forrest[row][col] == '#' and \
                    forrest[row + square_size - slant_amount][col + slant_amount] == '#' and \
                    forrest[row + square_size - 2 * slant_amount][col + square_size] == '#' and \
                    forrest[row - slant_amount][col + square_size - slant_amount] == '#':
                    slanted_squares_count += 1
            return slanted_squares_count

        for row in range(len(forrest)):
            for col in range(len(forrest)):
                if forrest[row][col] != '#':
                    continue
                for square_size in range(1, len(forrest)):
                    if check_flat_square(row, col, square_size):
                        total_flat_squares += 1
                    total_slanted_squares += check_slanted_squares(row, col, square_size)
        print(f"3A: {total_flat_squares}, expected: {input_dict[file_name][0]}: VALID {total_flat_squares == input_dict[file_name][0] or input_dict[file_name][0] == -1}")
        print(f"3B: {total_slanted_squares}, expected: {input_dict[file_name][1]}: VALID {total_slanted_squares == input_dict[file_name][1] or input_dict[file_name][1] == -1}")
