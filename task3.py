import pandas as pd

data = {
    "Student":['A','B','C','D'],
    "Maths":[85,70,95,60],
    "Science":[90,65,88,75]
}

df = pd.DataFrame(data)

df["Total"] = df["Maths"] + df["Science"] #1

df["Average"] = df["Total"]/2 #2

highest_total = df.loc[df["Total"].idxmax(),"Student"] #3
print(f"Highest Total: Student {highest_total}")

sorted = df.sort_values(by="Average",ascending=False) #4
print("Sorted data: \n",sorted)

print("Avg > 80\n",df[df["Average"]>80]) #5