def extract_usernames(emails):
    myarray = emails
    modified_array = []
    unique_array = []
    for i in myarray:
        modify = i.lower().strip()
        indexremv = modify.find('@')
        result = modify[0:indexremv]
        modified_array.append(result)
    
    for i in modified_array:
        if i not in unique_array:
            unique_array.append(i)
    unique_array.sort()
    return unique_array

        
result = extract_usernames([" Alice@example.com ", "bob@EXAMPLE.com", "alice@example.com"])

print(result)

