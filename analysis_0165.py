import pandas as pd
import random
import string

# Load the CSV file
df = pd.read_csv('sample_data.csv')

# Print summary statistics
print("Summary Statistics:")
print(df.describe(include='all'))

# Print data structure
print("\nData Structure:")
print(df.dtypes)

# Generate a random file name
random_name = "analysis_" + ''.join(random.choices(string.digits, k=4)) + ".py"
print(f"\nScript saved as: {random_name}")

# Save this script to a randomly named file
with open(__file__, 'r') as f:
    script_content = f.read()

with open(random_name, 'w') as f:
    f.write(script_content)