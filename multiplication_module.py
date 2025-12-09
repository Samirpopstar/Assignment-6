
def multiplication_table(n, limit):
    table = []
    for i in range(1, limit + 1):
        result = n * i
        table.append((n, i, result))
    return table