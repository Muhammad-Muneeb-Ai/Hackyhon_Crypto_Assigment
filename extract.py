import requests
import json
import time
import logging
from datetime import datetime
import os

logger = logging.getLogger(__name__)

class DataExtractor:
    URL = "https://api.coingecko.com/api/v3/coins/markets"
    
    @classmethod
    def fetch_data(cls):
        params = {
            "vs_currency": "usd",
            "order": "market_cap_desc",
            "per_page": 20,
            "page": 1,
            "sparkline": "false"
        }
        
        try:
            response = requests.get(cls.URL, params=params)
            
            if response.status_code == 429:
                logger.warning("Rate limit exceeded. Waiting 60 seconds...")
                time.sleep(60)
                response = requests.get(cls.URL, params=params)
                
            response.raise_for_status()
            data = response.json()
            
            # Save raw data
            os.makedirs("logs", exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"logs/raw_data_{timestamp}.json"
            
            with open(filename, "w") as f:
                json.dump(data, f)
                
            logger.info(f"Successfully fetched and saved raw data to {filename}")
            return data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch data from CoinGecko: {e}")
            raise