with open("./input.txt") as f:
    lines = f.readlines()
    numbers = [int(line.strip()) for line in lines]
    num_dict = dict((f'{num}', 0) for num in set(numbers))
    for num in numbers:
        num_dict[f'{num}'] += 1

    three_max = sorted(num_dict.items(), key=lambda x: x[1], reverse=True)[:3]
    print(three_max)
    print(int(three_max[0][0]) * int(three_max[1][0]) * int(three_max[2][0]))

    three_min = sorted(num_dict.items(), key=lambda x: x[1], reverse=True)[-3:]
    print(three_min)
    print(int(three_min[0][0]) * int(three_min[1][0]) * int(three_min[2][0]))
