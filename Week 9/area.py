def triangle_area(b, h):
    if b <= 0 or h <= 0:
        raise ValueError
    area = 0.5 * b * h
    return area
