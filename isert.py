def insert_at_asc_place(values, new_value):
    for i, a in enumerate(values):
        if a >= new_value:
            return values[:i] + [new_value] + values[i:]
    return values + [new_value]


def sort(values):
    new_list = []
    for j in values:
        new_list = insert_at_asc_place(new_list, j)
    return new_list


print(sort([1, 2, -45, 3, -23, 4, 5, 6, 546, 7, 56, 7, 876, 3, 987, 7, 345, 5, 54, 34]))
