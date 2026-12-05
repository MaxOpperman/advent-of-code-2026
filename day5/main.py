import itertools

input_dict = {
    "./test.txt": [4268, 35332647],
    "input.txt": [24342, 38080805],
}

def do_instruction(current_number: int, action: str) -> int:
    if action.isdigit():
        return int(str(current_number) + action)
    if action.startswith('/'):
        # check round down
        return int(current_number // int(action[1:]))
    if action.startswith('*'):
        return int(current_number * int(action[1:]))
    if action == 'bksp':
        return int(str(current_number)[:-1]) if len(str(current_number)) > 1 else 0
    if action == 'oct':
        return int("{0:o}".format(current_number))
    if '->' in action:
        parts = action.split('->')
        return int(str(current_number).replace(parts[0], parts[1]))

for file_name, expected_output in input_dict.items():
    with open(file_name) as f:
        lines = f.readlines()
        instruction_set = [line.strip().split(' ') for line in lines][0]
        program = [item.lstrip('[').rstrip(']') for item in instruction_set]
        print(program)

        minute_results = {}
        for i in range(1, 4):
            for comb in itertools.product(program, repeat=i):
                current_minutes = 0
                for action in comb:
                    current_minutes = do_instruction(current_minutes, action)
                minute_results[comb] = current_minutes

        result_part_1 = sum(set(minute_results.values()))
        print("Result part 1 (sum of unique minute results):", result_part_1)
        print("Matched expected output:", expected_output) if (result_part_1 == expected_output[0] or expected_output[0] == -1) else print("Did NOT match expected output:", expected_output)

        new_instruction_set = {0: ()}
        possible_instructions = program[:]
        while new_instruction_set and len(possible_instructions):
            action = possible_instructions.pop(0)
            current_instruction_set = new_instruction_set.copy()
            for min, comb in current_instruction_set.items():
                new_comb = comb + (action,)
                new_min = do_instruction(min, action)
                if new_min < 10000 and new_min != min and new_min not in new_instruction_set:
                    new_instruction_set[new_min] = new_comb
                    possible_instructions = program[:]

        print("Max four digit results (unique):", sum(new_instruction_set.keys()))
        print("Matched expected output:", expected_output) if (sum(new_instruction_set.keys()) == expected_output[1] or expected_output[1] == -1) else print("Did NOT match expected output:", expected_output)
