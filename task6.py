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

# print("Data : " , df)

survival_rate = df.groupby('Sex')[['Survived']].mean() * 100 #1
print(survival_rate)

print(df.columns)

Avg_age = df.groupby('Pclass')[['Age']].mean() #2
print(Avg_age)

total = df.groupby('Pclass').size() #3
print(total)

highest_survived = df.groupby('Pclass')['Survived'].mean().idxmax() #4
print(highest_survived)

Avg_fair = df.groupby('Pclass')['Fare'].mean() #5
print(Avg_fair)

'''
    #Summary

The analysis shows that females had a higher survival rate than males. 
First-class passengers had the highest survival rate and paid the highest average fare. 
Third class had the most passengers and the lowest average fare.
Passenger class and gender had a strong impact on survival.

'''