def sort_lst_tup(tup):
    result = []
    for lst in tup:
        result.append(sorted(lst))
    return tuple(result)
