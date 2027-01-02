from typing import List
from sortedcontainers import SortedDict
#Return the modified sorted dictionary.
# It should take a sorted dictionary and a list of keys and remove the key-value pairs associated with those keys from the dictionary.
#we have a sorted dict and a key
#we want to find the same keys in both, and remove them from the dictionary
#we want to search, compare, remove, and then return the dict
#will look something like
# for key in keys:
# for ck, value in sortedDict.items():
# if ck == key:
#sorted_dict.popitem()

#return sorted_ct 
def remove_keys(sorted_dict: SortedDict[str, int], keys: List[str]) -> SortedDict[str, int]:
 for key in keys:
    sorted_dict.pop(key)

 return sorted_dict


#return a list of values associated with keys that come before the target key in sorted order.
#for key,value in sorteddict.items:
#before_target.append(value)
#if key == target break
def get_values_before_target(sorted_dict: SortedDict[str, int], target: str) -> List[int]:
    before_target = []

    for key,value in sorted_dict.items():
        if key == target:
            break
        else:
            before_target.append(value)
    return before_target

# do not modify below this line
print(remove_keys(SortedDict({'Alice': 25, 'Bob': 30, 'Charlie': 35}), ['Bob']))
print(remove_keys(SortedDict({'Alice': 25, 'Bob': 30, 'Charlie': 35, 'David': 40}), ['Bob', 'David']))
print(remove_keys(SortedDict({'Alice': 25, 'Bob': 30, 'Charlie': 35, 'David': 40, 'Eve': 45}), ['Alice', 'Eve']))

print(get_values_before_target(SortedDict({'Alice': 25, 'Bob': 30, 'Charlie': 35}), 'Bob'))
print(get_values_before_target(SortedDict({'Alice': 25, 'Bob': 30, 'Charlie': 35, 'David': 40}), 'David'))
print(get_values_before_target(SortedDict({'Alice': 25, 'Bob': 30, 'Charlie': 35, 'David': 40}), 'Charlie'))
print(get_values_before_target(SortedDict({'Alice': 25, 'Bob': 30, 'Charlie': 35, 'David': 40}), 'Bob'))
print(get_values_before_target(SortedDict({'Alice': 25, 'Bob': 30, 'Charlie': 35, 'David': 40}), 'Alice'))
