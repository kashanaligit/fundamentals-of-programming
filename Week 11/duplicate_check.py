def contains_duplicates(lst):
    myset = set(lst)
    if len(myset) < len(lst):
        return True
    else:
        return False