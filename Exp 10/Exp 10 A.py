# Import library
import pandas as pd

data = pd.read_csv("data.csv")

print("Original Data:")
print(data)

data['Age'].fillna(data['Age'].mean(), inplace=True)
data['Salary'].fillna(data['Salary'].mean(), inplace=True)

data.drop_duplicates(inplace=True)

print("\nCleaned Data:")
print(data)

print("\nData Info:")
print(data.info())

print("\nStatistical Summary:")
print(data.describe())

print("\nMissing Values:")
print(data.isnull().sum())

print("\nAverage Salary by Department:")
print(data.groupby('Department')['Salary'].mean())

print("\nSorted by Salary:")
print(data.sort_values(by='Salary', ascending=False))