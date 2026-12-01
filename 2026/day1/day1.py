import math
from collections import Counter

if __name__ == '__main__':
    with open('in.txt') as file:
        lines = file.read().splitlines()

    ids = list(map(int, lines))
    counter = Counter(ids)
    three_most_common = counter.most_common(3)
    three_least_common = counter.most_common()[-3:]

    print('Part 1:', math.prod([el[0] for el in three_most_common]))
    print('Part 2:', math.prod([el[0] for el in three_least_common]))
