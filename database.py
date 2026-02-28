            import os
            import logging
            from psycopg2 import pool
            from dotenv import load_dotenv

            load_dotenv()

            logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
            logger = logging.getLogger(__name__)

            class Database:
                _connection_pool = None

                @classmethod
                def initialize(cls):
                    if cls._connection_pool is None:
                        try:
                            # Neon ke liye SSL mode add kiya
                            cls._connection_pool = pool.SimpleConnectionPool(
                                1,
                                10,
                                database=os.getenv("DB_NAME", "crypto_db"),
                                user=os.getenv("DB_USER", "postgres"),
                                password=os.getenv("DB_PASSWORD", ""),
                                host=os.getenv("DB_HOST", "localhost"),
                                port=os.getenv("DB_PORT", "5432"),
                                sslmode='require'  # ⚠️ YEH LINE IMPORTANT HAI
                            )
                            logger.info("✅ Database connection pool created successfully with SSL.")
                            cls.create_tables()
                        except Exception as e:
                            logger.error(f"❌ Error creating connection pool: {e}")
                            raise

                @classmethod
                def get_connection(cls):
                    if cls._connection_pool is None:
                        cls.initialize()
                    return cls._connection_pool.getconn()

                @classmethod
                def return_connection(cls, conn):
                    if cls._connection_pool is not None:
                        cls._connection_pool.putconn(conn)

                @classmethod
                def create_tables(cls):
                    create_table_query = """
                    CREATE TABLE IF NOT EXISTS crypto_market (
                        id SERIAL PRIMARY KEY,
                        coin_id TEXT,
                        symbol TEXT,
                        name TEXT,
                        current_price FLOAT,
                        market_cap BIGINT,
                        total_volume BIGINT,
                        price_change_24h FLOAT,
                        market_cap_rank INTEGER,
                        volatility_score FLOAT,
                        extracted_at TIMESTAMP
                    );
                    """
                    create_index_1 = "CREATE INDEX IF NOT EXISTS idx_coin_id ON crypto_market (coin_id);"
                    create_index_2 = "CREATE INDEX IF NOT EXISTS idx_extracted_at ON crypto_market (extracted_at);"

                    conn = cls.get_connection()
                    try:
                        with conn.cursor() as cursor:
                            cursor.execute(create_table_query)
                            cursor.execute(create_index_1)
                            cursor.execute(create_index_2)
                        conn.commit()
                        logger.info("✅ Tables and indexes verified/created.")
                    except Exception as e:
                        conn.rollback()
                        logger.error(f"❌ Error creating tables: {e}")
                    finally:
                        cls.return_connection(conn)

                @classmethod
                def close_all_connections(cls):
                    """Close all connections in the pool (call when shutting down)"""
                    if cls._connection_pool is not None:
                        cls._connection_pool.closeall()
                        logger.info("All database connections closed.")

            # Initialize database on module import
            Database.initialize()