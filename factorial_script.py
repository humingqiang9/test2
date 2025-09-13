import random
import string


def generate_random_filename(extension='.py'):
    """Generates a random filename with the specified extension."""
    random_chars = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"factorial_func_{random_chars}{extension}"


def factorial(n):
    """
    Calculates the factorial of a non-negative integer n.
    
    Args:
        n (int): A non-negative integer.
        
    Returns:
        int: The factorial of n.
        
    Raises:
        ValueError: If n is negative.
        TypeError: If n is not an integer.
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def save_factorial_function(filename):
    """Saves the factorial function to a Python file."""
    func_code = '''
def factorial(n):
    """
    Calculates the factorial of a non-negative integer n.
    
    Args:
        n (int): A non-negative integer.
        
    Returns:
        int: The factorial of n.
        
    Raises:
        ValueError: If n is negative.
        TypeError: If n is not an integer.
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
'''
    with open(filename, 'w') as f:
        f.write(func_code)
    print(f"Function saved to {filename}")


if __name__ == "__main__":
    filename = generate_random_filename()
    save_factorial_function(filename)