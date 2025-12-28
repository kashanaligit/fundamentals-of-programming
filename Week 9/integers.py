def get_integers_from_stdin():
    numbers = []
    while True:
        try:
            num = int(input())
            numbers.append(num)
        except KeyboardInterrupt:
            break
        except ValueError:
            continue
    return numbers