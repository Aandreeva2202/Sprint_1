def digit_root(num):
    num = str(num)
    result = 0

    for i in range(len(num)):
        result += int(num[i])

    result = str(result)

    while len(result) != 1:
        result = int(result[0]) + int(result[1])
        result = str(result)

    print(result)

digit_root(4851)
digit_root(97569)
digit_root(889987)