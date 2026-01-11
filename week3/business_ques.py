import pandas as pd
df=pd.read_csv("cleaned_data.csv")

#What percentage of passengers survived the Titanic disaster?
Total_Passenger=len(df['PassengerId'])
survied=df['Survived'].sum()
Percentage=(Total_Passenger//survied)*100
print(f"percentage of passengers survived:{Percentage}%")

#Did males or females have a higher survival rate?
sex_count=df['Sex'].value_counts()
if sex_count[0]>sex_count[1]:
    print("higher survival rate: Male")
else:
    print("Female")

#Which passenger class (1st, 2nd, 3rd) had the highest survival rate?
pclass=df.groupby('Pclass')['Survived'].mean()
max=pclass.idxmax()
print(f"passenger class {max} had the highest survival rate")

#Do children (Age < 18) survive at a higher rate than adults?
child=(df[df['Age']<18])['Survived'].mean()
Adult=(df[df['Age']>=18])['Survived'].mean()
if child>Adult:
    print("Yes child has highest survival rate")
else:
    print("No adult has highest survival rate")

#Did passengers with family survive more than those alone?
family=df[(df['SibSp']+df['Parch'])>0]['Survived'].mean()
Alone=df[(df['SibSp']+df['Parch'])==0]['Survived'].mean()
if family>Alone:
    print("Yes family survive more than those alone")
else:
    print("No family survive not more than those alone")

#Do passengers who paid higher fares have a higher chance of survival?
fare_survival = df.groupby(pd.qcut(df['Fare'], 4))['Survived'].mean()
if fare_survival.iloc[-1] > fare_survival.iloc[0]:
    print("Yes passengers who paid higher fares survived more")
else:
    print("No higher fare did not increase survival")

#Which port of embarkation (C, Q, S) had passengers with the highest survival rate?
embarked = df.groupby('Embarked')['Survived'].mean()
highest_port = embarked.idxmax()
if highest_port==0:
 print("Port with highest survival rate: C")
elif highest_port==1:
 print("Port with highest survival rate: S")
elif highest_port==3:
 print("Port with highest survival rate: Q")

#What is the average age of passengers in each class (Pclass)?
avg=df.groupby('Pclass')['Age'].mean()
print(avg)

#Which numeric features are most correlated with survival?
print(df.corr(numeric_only=True)['Survived'])

#List passengers who survived with the highest fare or largest family?
df['FamilySize'] = df['SibSp'] + df['Parch']
survivors = df[df['Survived'] == 1]
# Highest fare survivor(s)
highest_fare = survivors[survivors['Fare'] == survivors['Fare'].max()]
# Largest family survivor(s)
largest_family = survivors[survivors['FamilySize'] == survivors['FamilySize'].max()]
print("Highest fare survivor(s):")
print(highest_fare)
print("\nLargest family survivor(s):")
print(largest_family)


