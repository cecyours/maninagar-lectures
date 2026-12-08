import numpy as np
grid = np.zeros((8, 8), dtype=int)
# grid[] = 1
# print(grid)
# print(grid.shape)
grid[1,4] = 1
grid[4,6] = 1
grid[:,2]=1
grid[3:6:2]=1
print(grid)
# start:stop:step
