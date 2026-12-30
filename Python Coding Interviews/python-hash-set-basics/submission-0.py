from typing import List, Set

 # It takes a list of strings and returns a hash set containing those strings.
#define a set for storage
#iterat through a list of stringes
#add those strings to the set
#return the set
def build_hash_set(keys: List[str]) -> Set[str]:
    my_set = set()
    
    for strings in keys:
        my_set.add(strings)
    return my_set


#iterate through the hash 
#iterate through the list
#compare each element 
#compare key to values in hash set
#if key to value = true append true else appen false
def check_keys(hash_set: Set[str], keys: List[str]) -> List[bool]:
    results = []
    
    for value in hash_set:
        for key in keys:
         if value == key:
            results.append(True)
        else:
            results.append(False)

    return results

# do not modify below this line

output1 = build_hash_set(["Alice", "Bob", "Charlie"])
print(type(output1))         # check the type of the output
print(sorted(list(output1))) # set order is not guaranteed so we need to sort the list

output2 = build_hash_set(["XY", "XX", "YY", "XY", "YX"]) 
print(type(output2))         # check the type of the output
print(sorted(list(output2))) # set order is not guaranteed so we need to sort the list

print(check_keys({"Alice", "Bob", "Charlie"}, ["Alice", "Bob", "Charlie", "David"]))
print(check_keys({'a', 'b', 'c'}, ['a', 'd', 'c']))
print(check_keys({'a', 'c'}, ['d', 'c']))
