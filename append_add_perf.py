from time import perf_counter_ns as p_c_ns


def test_append():
    l1 = []
    l2 = []

    for i, j in enumerate(range(1000)):
        l1.append(i)
        l2.append(-j)

    l1.extend(l2)
    return l1


def test_add():
    l1 = []
    l2 = []

    for i, j in enumerate(range(1000)):
        l1 += [i]
        l2 += [-j]

    return l1 + l2


perf_timer_append = p_c_ns()
for i in range(1000):
    test_append()
perf_timer_append = p_c_ns() - perf_timer_append

perf_timer_add = p_c_ns()
for i in range(1000):
    test_add()
perf_timer_add = p_c_ns() - perf_timer_add

print(f'append: {perf_timer_append}')
print(f'add: {perf_timer_add}')
print(perf_timer_append / perf_timer_add)
