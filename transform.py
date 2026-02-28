import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class DataTransformer:
    
    @classmethod
    def transform(cls, raw_data):
        transformed_data = []
        current_time = datetime.now()
        
        try:
            for item in raw_data:
                if not item.get("id") or item.get("current_price") is None:
                    logger.warning(f"Skipping invalid record: {item.get('id', 'Unknown')}")
                    continue
                    
                price_change = float(item.get("price_change_percentage_24h") or 0.0)
                total_volume = int(item.get("total_volume") or 0)
                
                volatility_score = abs(price_change) * total_volume
                
                transformed_record = {
                    "coin_id": str(item["id"]),
                    "symbol": str(item.get("symbol", "")).upper(),
                    "name": str(item.get("name", "")),
                    "current_price": float(item["current_price"]),
                    "market_cap": int(item.get("market_cap") or 0),
                    "total_volume": total_volume,
                    "price_change_24h": price_change,
                    "market_cap_rank": int(item.get("market_cap_rank") or 0),
                    "volatility_score": float(volatility_score),
                    "extracted_at": current_time
                }
                transformed_data.append(transformed_record)
                
            logger.info(f"Successfully transformed {len(transformed_data)} records.")
            return transformed_data
            
        except Exception as e:
            logger.error(f"Error during transformation: {e}")
            raise