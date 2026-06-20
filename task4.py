import kagglehub
import pandas as pd
import os

path = kagglehub.dataset_download("yasserh/titanic-dataset")
print("Path to dataset files:", path)


files_in_directory = os.listdir(path)

csv_file = None
for file in files_in_directory:
    if file.endswith('.csv'):
        csv_file = file
        break

if csv_file:
    full_csv_path = os.path.join(path, csv_file)
    df = pd.read_csv(full_csv_path)
    df.head()
else:
    print(f"No CSV file found in the directory: {path}")
    df = None 

print("Data : " , df) #1


print("First 10 Rows: \n",df.head(10)) #2


row,col = df.shape
print(f"No of Rows = {row} \nNo of Cols = {col}") #3

print(df.columns) #4

print("Missing Values : \n", df.isnull().sum()) #5

print("Summary Stats : \n", df.describe(include='all')) #6