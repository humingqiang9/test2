# R Script to Load CSV and Print Summary Statistics
# Generate random data if file doesn't exist, otherwise load file

# Check if command line argument is provided
args = commandArgs(trailingOnly=TRUE)

# Set filename
filename <- "data.csv"

if(length(args) > 0) {
  filename <- args[1]
}

# Check if file exists
if(!file.exists(filename)) {
  # Generate sample data if file doesn't exist
  cat("File", filename, "not found. Generating sample data...\n")
  df <- data.frame(
    ID = 1:100,
    Age = sample(18:80, 100, replace = TRUE),
    Income = round(rnorm(100, 50000, 15000)),
    Score = runif(100, 0, 100)
  )
  write.csv(df, filename, row.names = FALSE)
  cat("Sample data saved to", filename, "\n")
} else {
  # Load the CSV file
  df <- read.csv(filename)
}

# Print summary statistics
cat("\n=== Summary Statistics ===\n")
print(summary(df))

# Print structure of data
cat("\n=== Data Structure ===\n")
str(df)

# Print first few rows
cat("\n=== First 6 Rows ===\n")
print(head(df))