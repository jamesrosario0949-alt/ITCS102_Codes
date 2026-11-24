#def my_fanction
def my_function(numbers):
    fact = 1
    for x in range(numbers, 0, -1):
        fact *= x
    print(f"factorial of {numbers} is {fact}")
my_function(2)