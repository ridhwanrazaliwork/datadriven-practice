# anyone that search is an audience (Joining?)
# They will get an ad impression once (not every search) duplicates in user search
# Exclude ad campaigns with 'SALE' in its name.
# Sort by most impressions
from pyspark.sql import functions as F

# 1. Load catalog tables into DataFrames
# 2. Pipeline steps:
# - Deduplicate search_df to unique user_ids (prevents join fan-out)
# - Filter out campaigns containing 'SALE' in ad_campaign
# - Join impressions_df with unique searchers on user_id
# - Group by ad_campaign, count impressions, and order descending
search_df = spark.table("search_queries")
ad_df = spark.table("ad_impressions")

# do u need to assign it back to the df, does it overwrite? 
unique_searchers = search_df.select("user_id").distinct()
filtered_impressions = ad_df.filter(~F.col("ad_campaign").contains("SALE"))

joined_impressions = filtered_impressions.join(unique_searchers, on="user_id", how="inner")

final_impression = joined_impressions.groupBy("ad_campaign")\
                  .agg(F.count("impression_id")\
                  .alias("impression_count"))\
                  .orderBy(F.desc("impression_count"))
                  
final_impression.show(6)
