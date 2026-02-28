import logging
import time
import os
from apscheduler.schedulers.background import BackgroundScheduler
from extract import DataExtractor
from transform import DataTransformer
from load import DataLoader
from database import Database

os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("logs/etl.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class ETLPipeline:
    
    @classmethod
    def run_etl(cls):
        logger.info("Starting ETL Pipeline run...")
        try:
            raw_data = DataExtractor.fetch_data()
            transformed_data = DataTransformer.transform(raw_data)
            DataLoader.load(transformed_data)
            logger.info("ETL Pipeline run completed successfully.")
        except Exception as e:
            logger.error(f"ETL Pipeline run failed: {e}")

if __name__ == "__main__":
    logger.info("Initializing Database...")
    Database.initialize()
    
    ETLPipeline.run_etl()
    
    scheduler = BackgroundScheduler()
    scheduler.add_job(ETLPipeline.run_etl, 'interval', minutes=5)
    scheduler.start()
    logger.info("Scheduler started. Running ETL every 5 minutes. Press Ctrl+C to exit.")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Stopping scheduler gracefully...")
        scheduler.shutdown()
        logger.info("Scheduler stopped.")