#!/bin/bash

# This script downloads a text file from a URL, extracts specific data,
# and saves it in a Tab-Separated Values (TSV) file.

# The URL of the data file
DATA_URL="https://www.amfiindia.com/spages/NAVAll.txt"

# The name of the temporary file to store the downloaded data
TEMP_FILE="NAVAll.txt"

# The name of the output file
OUTPUT_FILE="output.tsv"

# Download the file from the URL.
# 'curl' is a command-line tool for transferring data with URLs.
echo "Downloading data from $DATA_URL..."
curl -s "$DATA_URL" -o "$TEMP_FILE"

# Check if the download was successful
if [ ! -f "$TEMP_FILE" ]; then
  echo "Error: Failed to download the file. Exiting."
  exit 1
fi

# Use 'grep' and 'awk' to process the data.
# 'grep' finds lines that contain 'Mutual Fund' to filter for scheme data.
# 'awk' is a powerful tool for text processing and extracting columns.
# It uses ';' as the field separator ('-F;').
# It prints the 4th column (Scheme Name) and the 5th column (Net Asset Value),
# separated by a tab character ('\t').
# The output is redirected to the output file.
echo "Extracting Scheme Name and Asset Value and saving to $OUTPUT_FILE..."
grep "Mutual Fund" "$TEMP_FILE" | awk -F';' '{print $4 "\t" $5}' > "$OUTPUT_FILE"

# Clean up the temporary file
rm "$TEMP_FILE"

echo "Done! Data has been successfully saved to $OUTPUT_FILE."
