import os
import dotenv

dotenv.load_dotenv()

SPARK_KAFKA_CONNECTOR_VERSION = os.getenv("SPARK_KAFKA_CONNECTOR_VERSION")

if __name__ == "__main__":
    if not SPARK_KAFKA_CONNECTOR_VERSION:
        raise ValueError("La variabile d'ambiente SPARK_KAFKA_CONNECTOR_VERSION non è impostata.")

    dirpath = os.path.dirname(__file__)
    os.system(f"spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.13:{SPARK_KAFKA_CONNECTOR_VERSION} {dirpath}/driver.py")