list = input("Enter the numbers of the list separated by commas: ").split(",")
set_list = set(list)
set_list = list(set_list)  # Convert back to list to allow sorting
set_list.sort()
print(set_list)