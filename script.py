import numpy as np
import pandas as pd

#Begin Process
#Import QKN1 Dataset
df = pd.read_excel('QKN1 Program Implementation Data Set.xlsx')

#IF duplicate rows exist IN dataset THEN REMOVE duplicates
df = df.drop_duplicates()

#CALCULATE AND STORE mean of all numeric variables, SORT by state
columns = ['Total Long-term Debt', 'Total Equity', 'Debt to Equity', 'Total Liabilities', 'Total Revenue']
state_mean = df.groupby('Business State')[columns].mean()

#CALCULATE AND STORE median of all numeric variables, SORT by state
state_median = df.groupby('Business State')[columns].median()

#CALCULATE AND STORE minimum of all numeric variables, SORT by state
state_min = df.groupby('Business State')[columns].min()

#CALCULATE AND STORE maximum of all numeric variables, SORT by state
state_max = df.groupby('Business State')[columns].max()

#IDENTIFY business in dataset with negative debt to equity
neg_debt_to_equity = df[df['Debt to Equity'] < 0]

#IF revenue = $0.00 THEN set debt to income result to “NULL” ELSE CALCULATE debt to income result as debt / revenue
debt_to_income = np.where(
    df['Total Revenue'] == 0,
    "NULL",
    df['Total Liabilities'] / df['Total Revenue']
)
#ADD debt to income ratio column in dataset, STORE debt to income results in debt to  income ratio column in dataset
df['Debt to Income'] = debt_to_income


#END process