import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt



USER = "root"
PASSWORD = "Root1234"
HOST = "localhost"
PORT = 3306
DB_NAME = "hero_Database"

try:

    engine=create_engine("mysql+mysqlconnector://root:Root1234@localhost/hero_Database")
    
    print("Task 1- read csv file")
    print("="*60)
    df=pd.read_csv("hero_sales_1year_2025.csv")
    print(df)
    print(60*"=")

    print(" Task 2- Data cleaning")
    print("="*60)
    # remove duplicates row
    df.drop_duplicates(inplace=True)

    # check null value 
    print("# Find null values \n")
    print(df.isnull().sum())

    # fill null value 
    print("# Fill null values\n")
    df["Payment_Method"]=df["Payment_Method"].fillna("Unknown")
    # verify  null values 
    print("# Again verify null values")
    print(df.isnull().sum())    

    #save the cleaned data into a new csv file
    df.to_csv("hero_clean_data.csv",index=False)

    #Store clean data into Mysql database
    df.to_sql('hero_bikes',con=engine,if_exists='replace',index=False)

    #retieve data from Mysql database
    df=pd.read_sql("SELECT * FROM hero_bikes",con=engine)

    print("="*60)
    print(" Hero Bikes- pandas data Analytics Report  ")
    print("="*60)

    print("Task 1 : add new column")
    df["Total_Sales_Amount"]=df["Units_Sold"]*df["Ex_Showroom_Price"]
    print(df)

    
    print("\nTask 2: using groupby for analysing total highest  revenue generate model  and total sold units ")
    model_analytics=df.groupby("Model_Name").agg({
        "Units_Sold":"sum",
        "Total_Sales_Amount":"sum"
    }).sort_values(ascending=False,by="Units_Sold")
    print(model_analytics)

    print("\nTask 3: Total unit sold by region")
    region_analysis=df.groupby("Region")["Units_Sold"].sum().sort_values(ascending=False)
    print(region_analysis)

    print("\nTask 4 : highest use payment method")
    payment_counts=df["Payment_Method"].value_counts()
    print(payment_counts)

    print("="*60)
    print("matplotlip using for creating graphs")
    model_sales=df.groupby("Model_Name")["Units_Sold"].sum()
    plt.figure(figsize=(10,6))
    plt.bar(model_sales.index,model_sales.values,color=['b','r','g'],label='model')
    plt.title("Hero Bikes=Model-wise Total Units sold")
    plt.xlabel("Model Name")
    plt.ylabel("Total units sold")
    plt.xticks(rotation=30, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.show()

    print("="*60)
    print("\n send data to excel ")
    df.to_excel("hero_report.xlsx",index=False)

    
except Exception as e:
    print(f" Error occur: {e}")