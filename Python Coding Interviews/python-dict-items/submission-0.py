from typing import Dict, List, Tuple

# that takes a dictionary of names and ages a
# returns a list of tuples where each tuple contains a name and an age.
#make both keys and values a list
# zip both lists as a tuple using # list(zip(list1, list2)) 
def get_dict_items(age_dict: Dict[str, int]) -> List[Tuple[str, int]]:
    keys = age_dict.keys()
    keys_list = list(keys)
    #keys turned into list
    value = age_dict.values()
    value_list = list(value)
    #values turned into list

    all_listitems = list(zip(keys_list ,value_list ))    

    return all_listitems 

# do not modify below this line
print(get_dict_items({'Alice': 25, 'Bob': 30, 'Charlie': 35}))
print(get_dict_items({'Alice': 25, 'Bob': 30, 'Charlie': 35, 'David': 40}))
print(get_dict_items({'Bob': 30, 'David': 40, 'Charlie': 35, 'Alice': 25, 'Eve': 45}))
print(get_dict_items({'Alice': 25, 'Bob': 30, 'Charlie': 35, 'David': 40, 'Eve': 45, 'Frank': 50}))
