def rotate(lst, step):
    if not lst:
        return

    n = len(lst)
    step = step % n  

    rotated = [0] * n

    for i in range(n):
        new_index = (i + step) % n
        rotated[new_index] = lst[i]

    for i in range(n):
        lst[i] = rotated[i]

nums = [1,2,3,4,5]
rotate(nums, 1)
print(nums)
