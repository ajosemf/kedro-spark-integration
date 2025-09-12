# from pyspark.sql import SparkSession
from pyspark.sql import DataFrame


# def source_node():
#     spark = SparkSession.builder.getOrCreate()
#     df = spark.read.csv("data/input.csv", header=True, inferSchema=True)
#     return df

def transformation_node(df: DataFrame) -> DataFrame:
    return df.withColumn("value_doubled", df["value"] * 2)

# def sink_node(df):
#     df.write.mode("overwrite").csv("data/output", header=True)
#     return "Data written to data/output/"
