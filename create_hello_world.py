import random
import string


def generate_random_filename(extension=".py"):
    """Generates a random filename with the specified extension."""
    characters = string.ascii_letters + string.digits
    random_string = ''.join(random.choice(characters) for _ in range(10))
    return random_string + extension


def main():
    # Generate a random filename
    filename = generate_random_filename()

    # Define the Python function code
    function_code = '''def hello_world():
    print('Привет, мир!')

# Call the function
hello_world()
'''

    # Write the code to the file
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(function_code)

    print(f"Файл '{filename}' успешно создан.")


if __name__ == "__main__":
    main()