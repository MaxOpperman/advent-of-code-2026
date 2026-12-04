input_dict = {
    "./test.txt": [16, None],
    "./test2.txt": [None, 16],
    "input.txt": [7979, 1724],
}
for file_name, expected_output in input_dict.items():
    with open(file_name) as f:
        lines = f.readlines()
        program = [line.strip() for line in lines]

        colors = ['r', 'o', 'y', 'g', 'b', 'v']
        total_instructions = 0

        def get_instructions_length(barcode) -> int:
            unique_colors = set(barcode).difference(set('?'))
            if len(unique_colors) <= 1:
                return 1

            for i in range(len(unique_colors), len(barcode) + 1):
                all_equal = True
                for j in range(i):
                    barcode_segment = sorted(barcode[j::i], key=lambda c: (c == '?', c))
                    if any(c != barcode_segment[0] and c != '?' for c in barcode_segment):
                        all_equal = False
                if all_equal:
                    return i

        for barcode in program:
            total_instructions += get_instructions_length(barcode)

        print(f"Total instructions: {total_instructions}, Expected: {expected_output[0]}") if (total_instructions == expected_output[0] or expected_output[0] == -1) else print(f"Did NOT match total instructions: {total_instructions}, Expected: {expected_output[0]}")

        single_barcode = ''.join(program)
        single_line_instructions = get_instructions_length(single_barcode)
        print(f"Single line instructions: {single_line_instructions}, Expected: {expected_output[1]}") if (single_line_instructions == expected_output[1] or expected_output[1] == -1) else print(f"Did NOT match single line instructions: {single_line_instructions}, Expected: {expected_output[1]}")
