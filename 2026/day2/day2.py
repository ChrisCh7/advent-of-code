import itertools

if __name__ == '__main__':
    with open('in.txt') as file:
        lines = file.read().splitlines()

    program = lines[0]

    waypoints = 'roygbv'
    cycler = itertools.cycle(waypoints)

    total_distance = 0
    current_distance = 0
    current_waypoint = next(cycler)

    for instr in program:
        while current_waypoint != instr or current_distance == 0:
            current_distance += 1
            current_waypoint = next(cycler)
        total_distance += current_distance
        current_distance = 0

    print('Part 1:', total_distance)
    print('Part 2:', 'TODO')
