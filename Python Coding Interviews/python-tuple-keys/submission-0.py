from typing import List, Set, Tuple

#that takes a 2D grid of integers and returns a set of tuples 
#where each tuple is a pair of the row and column.
def grid_to_set(grid: List[List[int]]) -> Set[Tuple[int, int]]:
    dict_of_pairs = set()
    #enumerating the elements in the 2d grid
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == 1:
                coords = (r,c)
                dict_of_pairs.add(coords)
    

 
    return dict_of_pairs





        #In grid algorithms (like islands, obstacles, or visited sets), 
        #you usually only add coordinates where the cell holds a target value 
        #(such as val == 1 or val != 0):
        
    


# do not modify below this line

output1 = grid_to_set([[1, 0, 1], [0, 1, 0], [1, 0, 1]])
print(type(output1))
print(sorted(list(output1)))
      
output2 = grid_to_set([[1, 0, 0], [0, 0, 0]])
print(type(output2))
print(sorted(list(output2)))

output3 = grid_to_set([[1, 1, 1], [1, 1, 1]])
print(type(output3))
print(sorted(list(output3)))

output4 = grid_to_set([[0, 0, 0], [0, 0, 0], [0, 0, 0]])
print(type(output4))
print(sorted(list(output4)))
