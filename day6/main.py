import networkx as nx

def create_adjacency_dict(input_lists):
    adjacency_dict = {}
    for line in input_lists:
        parts = line.split('-')
        if int(parts[0]) not in adjacency_dict:
            adjacency_dict[int(parts[0])] = list(map(int, parts[1].split(',')))
        else:
            adjacency_dict[int(parts[0])].extend(list(map(int, parts[1].split(','))))
        for node in map(int, parts[1].split(',')):
            if node not in adjacency_dict:
                adjacency_dict[node] = [int(parts[0])]
            else:
                adjacency_dict[node].append(int(parts[0]))
    return adjacency_dict

def get_corners(adjacency_dict):
    return [node for node, neighbors in adjacency_dict.items() if len(neighbors) == 2]

def get_corner_paths(corners, nx_graph):
    corner_paths = {}
    for i, corner in enumerate(corners): 
        for other_corner in corners[i+1:]:
            if (corner, other_corner) in corner_paths or (other_corner, corner) in corner_paths:
                continue
            corner_paths[(corner, other_corner)] = nx.shortest_path(nx_graph, source=str(corner), target=str(other_corner))
    return sorted(corner_paths.items(), key=lambda item: len(item[1]))

# next time I'm just going to construct the graph because this was stupid with part two
def part_one(adjacency_dict, nx_graph):
    corners = get_corners(adjacency_dict)
    
    sorted_corner_paths = get_corner_paths(corners, nx_graph)[:4]

    first_middle_corner_path = sorted_corner_paths[0]
    second_middle_corner_path = sorted_corner_paths[1]
    for corner_path in sorted_corner_paths[1:]:
        for node in first_middle_corner_path[0]:
            if node not in second_middle_corner_path[0]:
                second_middle_corner_path = corner_path

    first_path_middle = first_middle_corner_path[1][len(first_middle_corner_path[1]) // 2]
    second_path_middle = second_middle_corner_path[1][len(second_middle_corner_path[1]) // 2]

    middle_path = nx.shortest_path(nx_graph, source=first_path_middle, target=second_path_middle)
    middle_node = int(middle_path[len(middle_path) // 2])
    print("Middle node:", middle_node)
    return middle_node

input_dict = {
    "./test.txt": [6, None],
    "input.txt": [1461, '34,39'],
}
for file_name, expected_output in input_dict.items():
    with open(file_name) as f:
        lines = f.readlines()
        input = [line.strip() for line in lines]
        adjacency_dict = create_adjacency_dict(input)
        adjacency_list = [f"{node} {' '.join(map(str, neighbors))}" for node, neighbors in adjacency_dict.items()]
        G = nx.parse_adjlist(adjacency_list)

        middle_node = part_one(adjacency_dict, G)
        print("Part One expected output:", expected_output) if (middle_node == expected_output[0] or expected_output[0] == -1) else print("Did NOT match expected output:", expected_output)

        corner_paths = get_corner_paths(get_corners(adjacency_dict), G)[:4]
        # the top is greedy lol
        top_path = corner_paths[0][1][::-1]
        left_path = [corner_paths[i][1] for i in range(1, len(corner_paths)) if int(top_path[0]) in corner_paths[i][0]][0]
        if left_path[0] != top_path[0]:
            left_path = left_path[::-1]
        right_path = [corner_paths[i][1] for i in range(1, len(corner_paths)) if int(top_path[-1]) in corner_paths[i][0]][0]
        if right_path[0] != top_path[-1]:
            right_path = right_path[::-1]

        matrix = [top_path]
        for i in range(1, len(left_path)):
            row = nx.shortest_path(G, source=left_path[i], target=right_path[i])
            matrix.append(row)

        # hacky but works
        if 2026 in adjacency_dict.keys():
            node_1_indices = [(i, row.index('1')) for i, row in enumerate(matrix) if '1' in row]
            node_2_indices = [(i, row.index('2')) for i, row in enumerate(matrix) if '2' in row]
            node_3_indices = [(i, row.index('3')) for i, row in enumerate(matrix) if '3' in row]
            node_2026_indices = [(i, row.index('2026')) for i, row in enumerate(matrix) if '2026' in row]
            calculated_differences = {
                "Node 1": (node_1_indices[0][0] - 47, node_1_indices[0][1] - 30),
                "Node 2": (node_2_indices[0][0] - 29, node_2_indices[0][1] - 59),
                "Node 3": (node_3_indices[0][0] - 56, node_3_indices[0][1] - 35)
            }
            if calculated_differences["Node 1"] == calculated_differences["Node 2"] == calculated_differences["Node 3"]:
                print("All differences are the same:", calculated_differences["Node 1"])
            else:
                print("Differences are not the same:", calculated_differences)
            calculated_diff = node_2026_indices[0][0] - calculated_differences["Node 1"][0], node_2026_indices[0][1] - calculated_differences["Node 1"][1]
            print("Calculated differences:", calculated_diff)   
            print(f"Result: {calculated_diff[0]},{calculated_diff[1]}")
    print()
