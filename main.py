'''
Simple Cellular Automata Simulator
Author: Calc4me

Simulates simple cellular automata (i.e. rule 30, etc.) in Python using matplotlib.
'''
import matplotlib.pyplot as plt

def draw_rule(rule_number, steps=100, wrap=True, invert=False):
    gridsize = 2*steps+1
    grid = [[0 for _ in range(gridsize)] for _ in range(steps)]
    rulelist = list(f'{rule_number:08b}')[::-1]

    # Initial condition
    grid[0][gridsize // 2] = 1

    # Loop with edge handling
    for i in range(1, steps):
        for j in range(gridsize):
            if wrap:
                left   = grid[i-1][(j-1) % gridsize]
                center = grid[i-1][j]
                right  = grid[i-1][(j+1) % gridsize]
            else:
                left   = grid[i-1][j-1] if j > 0 else 0
                center = grid[i-1][j]
                right  = grid[i-1][j+1] if j < gridsize-1 else 0

            neighbors = f"{left}{center}{right}"
            grid[i][j] = int(rulelist[int(neighbors, 2)])

    # Display with matplotlib
    if invert == False:
        plt.imshow(grid, cmap="binary", interpolation="nearest")
    else:
        plt.imshow(grid, cmap="gray", interpolation="nearest")
    plt.axis("off")
    plt.title(f"Rule {rule_number}, {steps} steps")
    plt.show()


'''Interesting rules to try:
18 (Sierpinski Triangle)
30 (Random behaviour)
45 (Random behavior with less localized structures)
57 (More a fun one, looks like a 3D shape)
73 (Repetitive randomness)
75 (Random behaviour)
86 (Random again...)
89 (Random but in the other direction!)
105 (Bracket-like)
149 (Inverted randomness)
169 (An interesting structure)
193 (Another interesting structure with randomness)
225 (Shift all rows over by their position, invert, and you have the numbers in base 2)
'''

draw_rule(86, steps=300)