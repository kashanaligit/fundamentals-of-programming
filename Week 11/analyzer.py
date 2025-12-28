def analyze_courses(course_a, course_b):
    both = course_a.intersection(course_b)
    only_a = course_a.difference(course_b)
    only_b = course_b.difference(course_a)
    all = course_a.union(course_b)
    dis = course_a.isdisjoint(course_b)

    res = {'all': all,
           'both':both,
           'disjoint': dis,
           'only_a':only_a,
           'only_b':only_b,}
    return res