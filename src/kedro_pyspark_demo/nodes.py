from pyspark.sql import SparkSession

def source_node():
    spark = SparkSession.builder.getOrCreate()
    df = spark.read.csv("data/input.csv", header=True, inferSchema=True)
    return df

def transformation_node(df):
    # Exemplo: adicionar coluna com o dobro de uma variável numérica
    return df.withColumn("value_doubled", df["value"] * 2)

def sink_node(df):
    df.write.mode("overwrite").csv("data/output", header=True)
    return "Data written to data/output/"
