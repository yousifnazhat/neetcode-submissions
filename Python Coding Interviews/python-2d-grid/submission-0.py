from typing import List

#that takes a 2D grid grid and two integers r and c, 
# r is the index of a row and c is the index of a column. 
#t should return True if the cell at row r and column c  is within the bounds of the grid, 
#, and False otherwise.

# true if the cell r and c > is within bounds of grid , return true other wise
# while r,c  in gride 
    # if r , c == element in grid: 
        #return true
    # else:
    #     return false 
def in_bounds(grid: List[List[int]], r: int, c: int) -> bool:
    if 0<= r < len(grid) and 0<= c < len(grid[r]):
        return True
    else:
        return False

        


# do not modify below this line
print(in_bounds([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0, 0))
print(in_bounds([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2, 2))
print(in_bounds([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1, 1))
print(in_bounds([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 4, 3))
print(in_bounds([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3, 4))
print(in_bounds([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3, -1))
print(in_bounds([[1, 2, 3], [4, 5, 6], [7, 8, 9]], -1, 3))
