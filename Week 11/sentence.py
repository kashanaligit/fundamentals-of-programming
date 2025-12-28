import numpy as np

sentence = input('Enter a full sentence:\n')
set_result = set(sentence.split())
tuple_result = tuple(sorted(set_result))
array_result = np.array(tuple_result)

print('Original sentence:',sentence)

print('Set of unique words:',set_result)

print('Alphabetically sorted tuple:',tuple_result)

print('NumPy array of words:',array_result)