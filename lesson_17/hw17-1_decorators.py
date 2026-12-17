import logging

logging.basicConfig(level=logging.INFO,)


def log_calls(func):
    def wrapper(*args, **kwargs):
        logging.info(f"Call {func.__name__}: args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"{func.__name__} returned: {result}")
        return result
    return wrapper

def handle_exceptions(func):
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            return result
        except Exception as e:
            logging.error(f"Error in {func.__name__}: {e}")
            return None
    return wrapper

@log_calls
def add(a, b):
    return a + b

@log_calls
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

@handle_exceptions
def divide(a, b):
    return a / b


if __name__ == "__main__":
    add(2, 3)
    greet("Ann", greeting="Hi")
    print(divide(10, 2))
    print(divide(10, 0))
    print("Program continues work")