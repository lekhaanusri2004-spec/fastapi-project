
import os
import pymysql
from dotenv import load_dotenv

load_dotenv()

DB_PASSWORD = os.getenv("DB_PASSWORD")

if not DB_PASSWORD:
    raise ValueError("Database password not found!")

connection = pymysql.connect(
    host=os.getenv("python-cloud-db-anusri2004-322e.b.aivencloud.com"),
    port=int(os.getenv("19625")),
    user=os.getenv("avnadmin"),
    password=DB_PASSWORD,
    database=os.getenv("defaultdb"),
    ssl={}
)

print("Connected to Aiven Cloud Successfully!")

connection.close()