from pyspark.sql import SparkSession
import os

os.environ["PYSPARK_PYTHON"] = r".\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r".\venv\Scripts\python.exe"
spark =(
    SparkSession.builder.appName("Spark validation").master("local[*]").getOrCreate()
)

data = [
    (1,"Alice",5000),
    (2,"Bob",6000),
    (3,"Charlie",7000),
]

columns = ["id","name","salary"]

df= spark.createDataFrame(data,columns)

print("Spark started successfully")

df.show()

spark.stop()