import pandas as pd
import random
import string

# Create a sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 40, 22],
    'City': ['New York', 'London', 'Paris', 'Tokyo', 'Berlin'],
    'Salary': [50000, 60000, 70000, 80000, 45000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# Filter the DataFrame (e.g., people older than 25 with salary > 50000)
filtered_df = df[(df['Age'] > 25) & (df['Salary'] > 50000)]

print("\nFiltered DataFrame (Age > 25 and Salary > 50000):")
print(filtered_df)

# Generate a random filename
def generate_random_filename(length=8):
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(length))
    return random_name + '.py'

# Save the script to a randomly named .py file
random_filename = generate_random_filename()
print(f"\nSaving script to: {random_filename}")

# For demonstration, we'll just save this script itself to the new file
with open(__file__, 'r') as source_file:
    content = source_file.read()

with open(random_filename, 'w') as target_file:
    target_file.write(content)

print("Script saved successfully!")