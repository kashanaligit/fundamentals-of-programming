def analyze_nums(lst):
    float_list = []
    for x in lst:
        float_list.append(float(x))
    float_tuple = tuple(float_list)
    mini = min(float_tuple)
    maxi = max(float_tuple)
    count = len(float_tuple)
    unique = tuple(sorted(set(float_tuple)))
    reversed = float_tuple[::-1]
    mean = round(sum(float_tuple) / count, 2)
    return {
         "min": mini,
        "max": maxi,
        "count": count,
        "unique": unique,
        "reversed": reversed,
        "mean": mean
    }