#provided_list = [73, 12, 95, 41, -8, 27, 66, 30, -89, 54]

smallest_num = provided_list[0]
largest_num = provided_list[0]

for i in provided_list:
    if i > largest_num:
        largest_num = i
    elif i < smallest_num:
        smallest_num = i

print(smallest_num)
print(largest_num)
        
    
