def merge_sort(values: list):
    """
    :param values: An unsorted list containing numbers or strings.
    :return: The sorted list.
    """

    values_len = len(values)

    if values_len < 2:
        return values

    left = merge_sort(values[:values_len // 2])
    right = merge_sort(values[values_len // 2:])

    i = 0
    il = 0
    ir = 0

    while il < len(left) or ir < len(right):
        if il < len(left) and ir < len(right):
            if left[il] < right[ir]:
                values[i] = left[il]
                il += 1
            else:
                values[i] = right[ir]
                ir += 1
        elif il < len(left):
            values[i] = left[il]
            il += 1
        else:
            values[i] = right[ir]
            ir += 1
        i += 1
    return values


if __name__ == '__main__':
    lst = [1,5,78,9,3,9875,4,432,65,34565,7879,807,65432,3,45678,9,76543,21,345678]
    print(len(lst))
    print(merge_sort(lst))
    print(len(lst))
