def even_numbers(n):
    current_number = 0
    while current_number <= n:
        if current_number % 2 == 0:
            yield current_number
        current_number += 1

def fibonacci(n):
    left, right = 0, 1
    while left <= n:
        yield left
        left, right = right, left + right


if __name__ == "__main__":
    for x in even_numbers(8):
        print(x)
    print("--------------")
    for x in fibonacci(10):
        print(x)