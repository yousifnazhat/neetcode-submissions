from typing import List

#at the first time we found the number 7, we print the index and the element in the list of nums
#if 7 is not found then we return-1. probably by updating a and returning a variable
def get_index_of_seven(nums: List[int]) -> int:
    for i, element in enumerate(nums):
        if i == 7:
            return (i, element)
        else:
            return (-1, element)

#This is a really good approach that I liked because we're told by the question that there's a point between two values, whether it be X or some arbitrary value. We want to create a data structure to hold these two values, right?

#And so we iterate through a loop, like a while loop, while the values inside the list is less than 2. It cannot be greater than 2. We iterate for i and the name num, the name of the element in the list nums. And if num ever equals 7, that means we append the index, so i. And then what we do is that we return a value or a computation called actual distance. And what we do is that we do the first element in that list that we appended and subtract it by the second element, because it should only take the first two indexes per time 7 was mentioned without having the list be larger than 2, because we want only the two points. And then we return that computation. 

def get_dist_between_sevens(nums: List[int]) -> int:
    distance_values = []
    while len(distance_values) < 2:
        for idx, num in enumerate(nums):
            if num == 7:
                distance_values.append(idx)
   
    actual_distance = distance_values[1]-distance_values[0]

    return actual_distance


# do not modify below this line
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(get_index_of_seven([1, 2, 3, 4, 5, 6, 8, 9]))
print(get_index_of_seven([2, 4, 7, 5, 7, 8, 4, 2]))

print(get_dist_between_sevens([1, 2, 7, 4, 5, 6, 7, 8, 9]))
print(get_dist_between_sevens([2, 7, 7, 7, 8]))
print(get_dist_between_sevens([7, 4, 8, 4, 2, 7]))
