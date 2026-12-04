with open("./input.txt") as f:
    lines = f.readlines()
    program = [line.strip() for line in lines][0]
    print(program)

    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

    pattern_distance = dict([f"{waypoints[j]}{waypoints[i]}", (i - j) % len(waypoints)] for i in range(len(waypoints)) for j in range(len(waypoints)))
    for k, v in pattern_distance.items():
        if v == 0:
            pattern_distance[k] = 6
    print(pattern_distance)

    total_distance1 = pattern_distance[f"r{program[0]}"]
    for i in range(len(program)):
        if i == len(program) - 1:
            break
        total_distance1 += pattern_distance[f"{program[i]}{program[i+1]}"]
        print(f"Distance from {program[i]} to {program[i+1]}: {pattern_distance[f'{program[i]}{program[i+1]}']}")
    print(total_distance1)

    sorted_program = sorted(program, key=lambda x: waypoints.index(x) if waypoints.index(x) > 0 else len(waypoints), reverse=True)
    print(sorted_program)
    total_distance2 = pattern_distance[f"r{sorted_program[0]}"]
    for i in range(len(sorted_program)):
        if i == len(sorted_program) - 1:
            break
        total_distance2 += pattern_distance[f"{sorted_program[i]}{sorted_program[i+1]}"]
        print(f"Distance from {sorted_program[i]} to {sorted_program[i+1]}: {pattern_distance[f'{sorted_program[i]}{sorted_program[i+1]}']}")
    print(total_distance2)
