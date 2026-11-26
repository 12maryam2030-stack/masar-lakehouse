from pyspark.sql import functions as F

from masar.spark import get_spark


BRONZE = "./lakehouse/bronze"



def _lineage(df):

    return (df.withColumn("_ingested_at", F.current_timestamp())

              .withColumn("_source_file", F.input_file_name()))



def land_footrest(source_glob: str) -> None:

    spark = get_spark("land_footrest")

    raw = (spark.read

           .option("header", True)

           .option("mode", "PERMISSIVE")   # keep malformed rows, do not drop
           .option("encoding", "UTF-8")

           .csv(source_glob))

    _lineage(raw).write.format("delta").mode("append").save(f"{BRONZE}/footrest")



if __name__ == "__main__":

    land_footrest("data/raw/footrest.csv")

    print("landed")
    
