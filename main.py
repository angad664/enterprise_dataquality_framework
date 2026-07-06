from common.utils.spark_session import create_spark_session

def main():
    spark = create_spark_session()

    data = [
        (1,"John","John@gmail.com"),
        (2,"Sara","Sara@yahoo.com"),
        (3,"Mike", None),
    ]
    columns = ["customer_id", "name", "email"]

    df = spark.createDataFrame(data,columns)

    df.show(20,truncate = False)

    spark.stop()

    if __name__ =="__main__":
        main()