def sum(a: int, b: int) -> int:
    return a + b


first: int = int(input("Enter first number: "))
second: int = int(input("Enter second number: "))

result: int = sum(first, second)
print(f"The sum of {first} and {second} is {result}.")
