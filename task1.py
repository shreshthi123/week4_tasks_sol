import pandas as pd

data = {
    "Name":['Alice','Bob','Charlie','David'],
    "Age":[21,19,22,20],
    "City":["Delhi","Mumbai","Ahmedabad","Pune"]
}
 
df = pd.DataFrame(data) #1 
print(df.head(2)) #2
print(df.columns) #3
print(df.shape) #4
print(df.info()) #5