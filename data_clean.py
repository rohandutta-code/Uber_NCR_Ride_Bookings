import pandas as pd
df=pd.read_csv(r"C:\Users\Duggu\Documents\Real_Project\ncr_ride_bookings.csv")
# print(df.head())
#print(df.describe())
#print(df.info())

df.columns=df.columns.str.lower().str.replace(" ","_") #column name lower case & replace " " with "_"
#print(df.info())

df=df.drop(columns=["cancelled_rides_by_customer","cancelled_rides_by_driver","incomplete_rides"]) #remove columns from database
#print(df.info())

df["customer_id"]=df["customer_id"].str.replace('"','') #remove commas form columns
df["booking_id"]=df["booking_id"].str.replace('"','')
print(df.head())

from sqlalchemy import create_engine #data upload in sql
username="root"
password="123456"
host="localhost"
port="3306"
database="uber"
engine=create_engine(f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}")

table_name="data"
df.to_sql(table_name,engine,if_exists="replace",index=False)