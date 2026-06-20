import pandas as pd

data = {
    "Product":['Laptop','Mouse','Keyboard','Monitor'],
    "Price":[50000,500,1500,12000],
    "Quantity":[5,20,15,7]
}

df = pd.DataFrame(data)
print(df["Product"]) #1
print(df[["Product","Price"]]) #2
print(df[df["Price"]>1000]) #3
print(df[df["Quantity"]<10]) #4
print(df[(df["Price"]>1000) & (df["Quantity"]<10)]) #5