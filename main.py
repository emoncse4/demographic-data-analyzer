from demographic_data_analyzer import calculate_demographic_data

# Specify the CSV file path
file_path = 'adult.data.csv'

# Run the demographic data analysis
results = calculate_demographic_data(print_data=True)

# Optionally, print results in a loop (already printed if print_data=True)
for key, value in results.items():
    print(f"{key}: {value}")
