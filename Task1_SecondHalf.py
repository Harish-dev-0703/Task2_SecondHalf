import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
df = pd.read_csv("clean_data.csv")
#os.makedirs("../reports/figures", exist_ok=True)
#print(df)
data = df.groupby("department")["salary"].mean()
plt.bar(data.index,data.values,label="Average Salary")
plt.title("Salary Detail")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.legend()
plt.savefig("reports/figures/bar.png")
plt.show()

plt.hist(df["salary"], bins = 5)
plt.title("Salary Detail")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.legend()
plt.savefig("reports/figures/histogram.png")
plt.show()

plt.scatter(df["salary"],df["department"])
plt.title("Salary VS Department")
plt.xlabel("Salary")
plt.ylabel("Department")
plt.savefig("reports/figures/scatter.png")
plt.show()

plt.plot(data.index,data.values,marker="o",label="Average Salary")
plt.title("Salary Detail")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.legend()
plt.savefig("reports/figures/lines.png")
plt.show()

sns.boxplot(data=df,x="department",y="salary")
plt.title("Salary Distribution by Department")
plt.xlabel("Department")
plt.ylabel("Salary")

plt.savefig("reports/figures/box.png")
plt.show()