def test(value: int) -> bool:
    """

    :param value: 
    :return: 
    """
    print(value)
    if value < 0:
        return True
    return False


x = [1,2,3] + test(123)
print(x)
