import logging
from database import Database

logger = logging.getLogger(__name__)

class DataLoader:
    
    @classmethod
    def load(cls, transformed_data):
        if not transformed_data:
            logger.warning("No data to load.")
            return
            
        insert_query = """
        INSERT INTO crypto_market (
            coin_id, symbol, name, current_price, market_cap, total_volume, 
            price_change_24h, market_cap_rank, volatility_score, extracted_at
        ) VALUES (
            %(coin_id)s, %(symbol)s, %(name)s, %(current_price)s, %(market_cap)s, 
            %(total_volume)s, %(price_change_24h)s, %(market_cap_rank)s, 
            %(volatility_score)s, %(extracted_at)s
        );
        """
        
        conn = Database.get_connection()
        try:
            with conn.cursor() as cursor:
                for record in transformed_data:
                    cursor.execute(insert_query, record)
            conn.commit()
            logger.info(f"Successfully loaded {len(transformed_data)} records into database.")
        except Exception as e:
            conn.rollback()
            logger.error(f"Error loading data into database: {e}")
            raise
        finally:
            Database.return_connection(conn)