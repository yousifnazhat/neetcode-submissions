import heapq
from typing import List

# which takes a list of integers
#returns the integers in reverse sorted order.
#You should use the tuple technique described above to achieve this.
def get_reverse_sorted(nums: List[int]) -> List[int]:
  heap = [] # min heap
  # Initialize an empty heap
# Initialize an empty results list
  result = []

# Iterate through nums
  for num in nums:
    # Create a tuple containing:
        # Negated number as priority
        # Original number as value
    pair = (-(num), num)
    # Push the tuple onto the heap
    heapq.heappush(heap, pair)
# While the heap is not empty
    # Pop a tuple from the heap
    # Retrieve the original number at index 1
    # Append that number to results
  while heap:
    pair = heapq.heappop(heap)
    original_number = pair[1]
    result.append(original_number)

    
  return result
# Return results



# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
