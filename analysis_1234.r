# R script to load CSV and print summary statistics
csv_file <- "sample_data.csv"

# Load the CSV file
data <- read.csv(csv_file)

# Print summary statistics
print("Summary Statistics:")
print(summary(data))

# Print structure of the data
print("Data Structure:")
str(data)