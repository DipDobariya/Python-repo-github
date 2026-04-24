import math
x = float(input("Enter a number (x): "))
y = float(input("Enter another number (y): "))

nums = list(map(float, input("Enter multiple numbers separated by space: ").split()))

print("\n--- Mathematical Function Results ---")

print(f"abs({x})       = {abs(x)}")
print(f"ceil({x})      = {math.ceil(x)}")
print(f"floor({x})     = {math.floor(x)}")
print(f"exp({x})       = {math.exp(x)}")
print(f"fabs({x})      = {math.fabs(x)}")
print(f"log10({x})     = {math.log10(x) if x > 0 else 'undefined (x must be > 0)'}")
print(f"min({nums})    = {min(nums)}")
print(f"max({nums})    = {max(nums)}")
print(f"modf({x})      = {math.modf(x)}  # (fractional_part, integer_part)")
print(f"pow({x}, {y})  = {pow(x, y)}")
print(f"round({x})     = {round(x)}")
print(f"round({x}, 2)  = {round(x, 2)}")
print(f"sqrt({x})      = {math.sqrt(x) if x >= 0 else 'undefined (x must be >= 0)'}")
