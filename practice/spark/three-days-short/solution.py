from pyspark.sql import functions as F

# Step 1: Load the table
df = spark.table("page_views")

# Step 2: Select only the columns we need (drop view_id, page_url, etc. early)
df_selected = df.select("user_id", "viewed_at")

# Step 3: Filter to 2025-01-01 .. 2025-12-28 INCLUSIVE.
#         "up to and including Dec 28" => viewed_at < '2025-12-29'
df_filtered = df_selected.filter(
  (F.col("viewed_at") >= F.lit("2025-01-01")) &
  (F.col("viewed_at") <  F.lit("2025-12-29"))
)

# Step 4: Group rows by user_id (NULLs form their own group)
df_grouped = df_filtered.groupBy("user_id")

# Step 5: Count every row per group -> new column total_views
result = df_grouped.agg(F.count("*").alias("total_views"))

# Step 6: Trigger the job and inspect
result.show()
