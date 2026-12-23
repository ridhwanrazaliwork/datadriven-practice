from pyspark.sql import functions as f
from pyspark.sql.window import Window

api_df = spark.table("api_tokens")


# Count of unique owners in 2025
# create a new column for issued year
api_df_year = api_df.withColumn("issued_year", f.year("issued"))
# api_df_year.show(5)
# filter 2026 api first and remove duplicates and count
distinct_owners = api_df_year.filter("issued_year = 2026").select(f.count_distinct("owner_id", "issued_year"))
