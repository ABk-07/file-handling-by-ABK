import numpy as np   # import numpy library for math operations

# open the CSV file in read mode
file = open("Loan_prediction_dataset.csv", "r")

# read the loan amount column into a numpy array
# delimiter="," → values are separated by commas
# skip_header=1 → skip the first row (column names)
# usecols=8 → take the 9th column (index starts at 0)
loan_amounts = np.genfromtxt(
    file,
    delimiter=",",
    skip_header=1, 
    usecols=8, 
    dtype=float,
    invalid_raise=False
)

# calculate mean, median, and standard deviation (ignoring missing values)
mean_value = np.nanmean(loan_amounts)
median_value = np.nanmedian(loan_amounts)
std_value = np.nanstd(loan_amounts)

# print the results
print("Mean Loan Amount:", mean_value)
print("Median Loan Amount:", median_value)
print("Standard Deviation:", std_value)

# close the file
file.close()
