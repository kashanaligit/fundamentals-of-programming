def longest_word(path):
    myfile = open(path, 'r')
    allines = myfile.readlines()
    myfile.close()
    
    myarray = []
    for line in allines:
        myarray += line.strip().split(" ")
    longest_word = myarray[0]
    for word in myarray:
        if len(longest_word) < len(word):
            longest_word = word
    return longest_word