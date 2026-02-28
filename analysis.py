        from database import db

        class DataAnalyzer:
            def get_top_5_gainers(self):
                """Top 5 coins by 24h price change"""
                conn = db.get_connection()
                cur = conn.cursor()
                query = """
                SELECT name, symbol, price_change_24h 
                FROM crypto_market 
                WHERE extracted_at = (SELECT MAX(extracted_at) FROM crypto_market)
                ORDER BY price_change_24h DESC 
                LIMIT 5;
                """
                cur.execute(query)
                result = cur.fetchall()
                cur.close()
                db.return_connection(conn)
                return result

            def get_top_5_by_market_cap(self):
                """Top 5 coins by market cap"""
                conn = db.get_connection()
                cur = conn.cursor()
                query = """
                SELECT name, symbol, market_cap 
                FROM crypto_market 
                WHERE extracted_at = (SELECT MAX(extracted_at) FROM crypto_market)
                ORDER BY market_cap DESC 
                LIMIT 5;
                """
                cur.execute(query)
                result = cur.fetchall()
                cur.close()
                db.return_connection(conn)
                return result

            def get_average_market_cap(self):
                """Average market cap"""
                conn = db.get_connection()
                cur = conn.cursor()
                query = """
                SELECT AVG(market_cap) as avg_market_cap
                FROM crypto_market 
                WHERE extracted_at = (SELECT MAX(extracted_at) FROM crypto_market);
                """
                cur.execute(query)
                result = cur.fetchone()
                cur.close()
                db.return_connection(conn)
                return result[0] if result else 0

            def get_total_market_cap(self):
                """Total market cap of all coins"""
                conn = db.get_connection()
                cur = conn.cursor()
                query = """
                SELECT SUM(market_cap) as total_market_cap
                FROM crypto_market 
                WHERE extracted_at = (SELECT MAX(extracted_at) FROM crypto_market);
                """
                cur.execute(query)
                result = cur.fetchone()
                cur.close()
                db.return_connection(conn)
                return result[0] if result else 0

            def get_volatility_ranking(self):
                """Top 5 most volatile coins"""
                conn = db.get_connection()
                cur = conn.cursor()
                query = """
                SELECT name, symbol, volatility_score
                FROM crypto_market 
                WHERE extracted_at = (SELECT MAX(extracted_at) FROM crypto_market)
                ORDER BY volatility_score DESC 
                LIMIT 5;
                """
                cur.execute(query)
                result = cur.fetchall()
                cur.close()
                db.return_connection(conn)
                return result

            def get_latest_data(self):
                """Get latest data for all coins"""
                conn = db.get_connection()
                cur = conn.cursor()
                query = """
                SELECT name, symbol, current_price, market_cap, total_volume, 
                       price_change_24h, market_cap_rank, volatility_score
                FROM crypto_market 
                WHERE extracted_at = (SELECT MAX(extracted_at) FROM crypto_market)
                ORDER BY market_cap_rank;
                """
                cur.execute(query)
                result = cur.fetchall()
                cur.close()
                db.return_connection(conn)
                return result