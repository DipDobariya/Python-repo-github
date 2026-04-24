def power(x, y=2):
    result = 1
    for i in range(y):
        result = result * x
    return result

print(power(8))     
print(power(3, 3))   
