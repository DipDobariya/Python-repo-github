def average(*values):
    if len(values) == 0:
        return "No values provided"
    return sum(values) / len(values)

print(average(10, 20, 30, 40))
