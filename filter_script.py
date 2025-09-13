import pandas as pd
import random
import string

# Create a sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 32, 18, 47, 22],
    'City': ['New York', 'London', 'Paris', 'Tokyo', 'Berlin'],
    'Salary': [70000, 85000, 50000, 120000, 65000]
}
df = pd.DataFrame(data)

# Filter the DataFrame (e.g., people older than 25 with salary > 60000)
filtered_df = df[(df['Age'] > 25) & (df['Salary'] > 60000)]

# Display results
print("Original DataFrame:")
print(df)
print("\nFiltered DataFrame (Age > 25 and Salary > 60000):")
print(filtered_df)

# Save to a randomly named .py file
random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + '.py'
filtered_df.to_csv(random_name, index=False)
print(f"\nFiltered DataFrame saved to {random_name}")