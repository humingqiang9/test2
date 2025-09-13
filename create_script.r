# R script to load CSV and print summary statistics
# Generate a random file name
random_name <- paste0("analysis_", sample(1000:9999, 1), ".r")
csv_file <- "sample_data.csv"

# Load the CSV file
data <- read.csv(csv_file)

# Print summary statistics
print("Summary Statistics:")
print(summary(data))

# Print structure of the data
print("Data Structure:")
print(str(data))

# Save the script to a randomly named file
script_content <- c(
"# R script to load CSV and print summary statistics",
"csv_file <- 'sample_data.csv'",
"",
"# Load the CSV file",
"data <- read.csv(csv_file)",
"",
"# Print summary statistics",
"print('Summary Statistics:')",
"print(summary(data))",
"",
"# Print structure of the data",
"print('Data Structure:')",
"print(str(data))"
)

writeLines(script_content, random_name)
print(paste("Script saved as:", random_name))