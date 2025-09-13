# R Script to Load CSV and Print Summary Statistics
# Generated on: Sys.Date()

# Set the path to your CSV file
csv_file <- "data.csv"

# Check if the file exists
if (!file.exists(csv_file)) {
  cat("File not found. Creating a sample CSV file for demonstration.\n")
  
  # Create sample data for demonstration
  sample_data <- data.frame(
    ID = 1:100,
    Age = sample(18:80, 100, replace = TRUE),
    Income = sample(20000:150000, 100, replace = TRUE),
    Score = runif(100, 0, 100)
  )
  
  # Write the sample data to a CSV file
  write.csv(sample_data, csv_file, row.names = FALSE)
  cat("Sample CSV file created.\n")
}

# Load the CSV file
data <- read.csv(csv_file)

# Print summary statistics
cat("Summary Statistics:\n")
print(summary(data))

# Print structure of the data
cat("\nData Structure:\n")
str(data)

# Additional statistics
cat("\nStandard Deviations:\n")
sapply(data, sd, na.rm = TRUE)

cat("\nVariances:\n")
sapply(data, var, na.rm = TRUE)