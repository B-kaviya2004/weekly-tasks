import pandas as pd
#print(pd.__version__)
df=pd.read_csv("train.csv")
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)
df['Age']=df['Age'].astype(int)
df.loc[df['Age']<=0,'Age']=1
df['Sex']=df['Sex'].replace({'male':0,'female':1})
df['Embarked']=df['Embarked'].replace({'C':0,'S':1,'Q':2})
del df['Cabin']
#print(df.head().to_string())
df.drop_duplicates(inplace=True)

df.to_csv("cleaned_data.csv",index=None)

print(df.corr(numeric_only=True))
