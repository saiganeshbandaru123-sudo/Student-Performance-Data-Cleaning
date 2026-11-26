import pandas as pd

# Load the raw dataset
df = pd.read_csv("student-mat.csv", sep=";")

print("Original Dataset Shape:", df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Remove extra spaces from text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Replace empty strings with missing values
df = df.replace(r"^\s*$", pd.NA, regex=True)

# Correct numeric data types
for col in df.columns:
    if col in df.select_dtypes(include="object").columns:
        continue

    df[col] = pd.to_numeric(df[col], errors="coerce")

# Fill missing numerical values with median
for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

# Fill missing text values with mode
for col in df.select_dtypes(include="object").columns:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].mode()[0])

# Standardize text values
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.lower()

# Save cleaned dataset
df.to_csv("student_performance_cleaned.csv", index=False)

# Save data quality report
report = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Missing Values": df.isnull().sum().values
})
report.to_csv("data_quality_report.csv", index=False)

print("\nCleaning Completed!")
print("Cleaned Dataset Shape:", df.shape)
print("Cleaned file saved successfully.")
