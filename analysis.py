from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, round
from pyspark.sql.types import DoubleType
from pyspark.sql.functions import when

spark = SparkSession.builder.appName("OD_Analysis").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

# Load data
df = spark.read.csv("vdh-pud-overdose-ed-visits-by-year-and-geography.csv", header=True, inferSchema=False)

# Rename columns
df = df.withColumnRenamed("Overdose ED Visit Year", "year") \
       .withColumnRenamed("Overdose ED Visit Drug Type", "drug_type") \
       .withColumnRenamed("Overdose ED Visit Patient Geography Name", "locality") \
       .withColumnRenamed("Overdose ED Visit Patient Geography Level", "geo_level") \
       .withColumnRenamed("Overdose ED Visit Count", "visit_count") \
       .withColumnRenamed("Overdose ED Visit Rate per 10,000 visits", "rate")

# Clean
df = df.withColumn("rate", when(col("rate") == "*", None).otherwise(col("rate").cast(DoubleType())))
df = df.withColumn("visit_count", when(col("visit_count") == "*", None).otherwise(col("visit_count").cast(DoubleType())))
df = df.withColumn("year", col("year").cast("integer"))
df = df.dropna(subset=["year", "drug_type", "locality", "rate"])
df = df.filter(col("geo_level") == "Locality")
df.createOrReplaceTempView("od")

# Export Analysis 1: Rate by drug type
spark.sql("""
    SELECT drug_type, round(avg(rate), 2) as avg_rate
    FROM od GROUP BY drug_type ORDER BY avg_rate DESC
""").toPandas().to_csv("output_drug_type.csv", index=False)

# Export Analysis 2: Trend by year
spark.sql("""
    SELECT year, round(avg(rate), 2) as avg_rate
    FROM od WHERE drug_type = 'All Drug'
    GROUP BY year ORDER BY year ASC
""").toPandas().to_csv("output_yearly_trend.csv", index=False)

# Export Analysis 3: Top 10 localities
spark.sql("""
    SELECT locality, round(avg(rate), 2) as avg_rate
    FROM od WHERE drug_type = 'All Drug'
    GROUP BY locality ORDER BY avg_rate DESC LIMIT 10
""").toPandas().to_csv("output_top10.csv", index=False)

# Export Analysis 4: Drug type by year
spark.sql("""
    SELECT year, drug_type, round(avg(rate), 2) as avg_rate
    FROM od WHERE drug_type != 'All Drug'
    GROUP BY year, drug_type ORDER BY year ASC, avg_rate DESC
""").toPandas().to_csv("output_drugtype_by_year.csv", index=False)

print("=== ALL CSV FILES EXPORTED ===")
print("output_drug_type.csv")
print("output_yearly_trend.csv")
print("output_top10.csv")
print("output_drugtype_by_year.csv")
