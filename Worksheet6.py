#Q1.Importing pandas
import pandas as pd
print("Pandas Version:",pd.__version__)

#Creating DataFrame
data={
    'Name':['Alice','Bob','Charlie','David'],
    'Age':[25,30,35],
    'City':['New York','Los Angeles','Chicago','Houston']
}
df=pd.DataFrame(data)
print("DataFrame:",df)


#Q2.Creating Series
S1=pd.Series([100,200,300,400,50])
print("Series S1",S1)

#Accessing Elements of Series
print("Second Element",S1[1])
print("Fourth Element",S1[3])

#Series Operation
S2=pd.Series([10,20,30,40,50])
result=S1+S2
print("Element wise addition of S1 and S2:",result)

#Q3.Data Frame column access
print("Name and City Columns:"df[['Name','City']])

#Adding a new column
df['Salary']=[50000,60000,70000]

#Basic Statistics on Data Frame
avg_age=df['Age'].mean()
total_salary=df['Salary'].sum()
print("Average Age:",avg_age)
print("Total Salary:",total_salary)

#Q4.Conditional Filtering
filtered_df=df[df['Age']>28]
print("Filtered DataFrame (Age>28):",filtered_df)

#Setting and Resetting Index
df_indexed=df.set_index('Name')
print("DataFrame with Name as Index:",df_indexed)

df_reset=df_indexed.reset_index()
print("DataFrame after Resetting Index:",df_reset)

#Q5.Reading CSV File
#When we don't have csv file we can create a sample csv file using below code
import io
csv_data="""Name,Department,Salary
John,Sales,50000
Jane,Marketing,60000
Emily,HR,55000
"""
employees=pd.read_csv(io.StringIO(csv_data))
print("Employees DataFrame from CSV:",employees)

#CSV data manupulation
filtered_employees=employees[employees['Salary']>55000]
print("Employees with Salary >55000:",filtered_employees[['Name','Department']])

#Q6.Grouping by Department
grouped_avg=employees.groupby('Department')['Salary'].mean()
print("Average Salary by Department:",grouped_avg)

#Aggregation min and max saklary
agg_salary=employees.groupby('Department')['Salary'].agg(['max','min'])
print("Max and Min Salary by Department:",agg_salary)

#Q7.Merging two DataFrames
df1=pd.DataFrame({
    'Name':['John','Jane','Emily'],
    'Department':['Sales','Marketing','HRs']
})

df2=pd.DataFrame({
    'Name':['John','Jane','Emily]']
})
merge_df=pd.merge(df1,df2,on='Name')
print("Merged DataFrame:",merge_df)

#Q8.Sorting Data
sorted_df=merged_df.sort_values(by='Experience(Years)',ascending=False)
print("Sorted DataFrame by Experience:",sorted_df)





