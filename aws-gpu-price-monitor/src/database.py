import sqlite3
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from decimal import Decimal


class PriceDatabase:
    def __init__(self, db_path: str):
        self.db_path = db_path
        # Ensure parent directory exists
        os.makedirs(os.path.dirname(db_path), exist_ok=True)

    def _get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def init_db(self):
        """Initialize database tables"""
        conn = self._get_connection()
        cursor = conn.cursor()

        # Create price_records table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS price_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME NOT NULL,
                instance_type TEXT NOT NULL,
                gpu_model TEXT NOT NULL,
                region TEXT NOT NULL,
                price DECIMAL(10,3) NOT NULL,
                data_source TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Create index
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_gpu_model_timestamp
            ON price_records (gpu_model, timestamp)
        ''')

        # Create notifications table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME NOT NULL,
                notification_type TEXT NOT NULL,
                summary TEXT NOT NULL,
                sent BOOLEAN DEFAULT FALSE,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Create notification state table for tracking notification count
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notification_state (
                id INTEGER PRIMARY KEY,
                last_notification_date TEXT,
                notification_count_today INTEGER DEFAULT 0
            )
        ''')

        # Initialize notification state if not exists
        cursor.execute('SELECT COUNT(*) FROM notification_state')
        if cursor.fetchone()[0] == 0:
            cursor.execute('INSERT INTO notification_state (id, last_notification_date, notification_count_today) VALUES (1, NULL, 0)')

        conn.commit()
        conn.close()

    def insert_price(self, record: Dict):
        """Insert a price record"""
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO price_records (timestamp, instance_type, gpu_model, region, price, data_source)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            record['timestamp'],
            record['instance_type'],
            record['gpu_model'],
            record['region'],
            float(record['price']),
            record['data_source']
        ))

        conn.commit()
        conn.close()

    def get_latest_prices(self) -> Dict:
        """Get the latest price for each GPU model"""
        conn = self._get_connection()
        cursor = conn.cursor()

        # Get latest record per gpu_model
        cursor.execute('''
            SELECT pr.* FROM price_records pr
            INNER JOIN (
                SELECT gpu_model, MAX(timestamp) as max_ts
                FROM price_records
                GROUP BY gpu_model
            ) grouped ON pr.gpu_model = grouped.gpu_model AND pr.timestamp = grouped.max_ts
        ''')

        rows = cursor.fetchall()
        conn.close()

        result = {}
        for row in rows:
            result[row['gpu_model']] = {
                'timestamp': row['timestamp'],
                'instance_type': row['instance_type'],
                'gpu_model': row['gpu_model'],
                'region': row['region'],
                'price': Decimal(str(row['price']))
            }
        return result

    def get_history(self, gpu_model: str, days: int = 30) -> List[Dict]:
        """Get historical price data"""
        conn = self._get_connection()
        cursor = conn.cursor()

        cutoff = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d %H:%M:%S')

        cursor.execute('''
            SELECT timestamp, instance_type, gpu_model, region, price
            FROM price_records
            WHERE gpu_model = ? AND timestamp >= ?
            ORDER BY timestamp ASC
        ''', (gpu_model, cutoff))

        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    def get_daily_aggregated(self, gpu_model: str, days: int = 30) -> List[Dict]:
        """Get daily aggregated prices (max per day)"""
        conn = self._get_connection()
        cursor = conn.cursor()

        cutoff = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d %H:%M:%S')

        cursor.execute('''
            SELECT DATE(timestamp) as date, MAX(price) as price, region, instance_type
            FROM price_records
            WHERE gpu_model = ? AND timestamp >= ?
            GROUP BY DATE(timestamp)
            ORDER BY date ASC
        ''', (gpu_model, cutoff))

        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    def get_weekly_aggregated(self, gpu_model: str, weeks: int = 30) -> List[Dict]:
        """Get weekly aggregated prices (max per week)"""
        conn = self._get_connection()
        cursor = conn.cursor()

        cutoff = (datetime.now() - timedelta(weeks=weeks)).strftime('%Y-%m-%d %H:%M:%S')

        cursor.execute('''
            SELECT
                strftime('%Y-%W', timestamp) as week,
                MAX(price) as avg_price,
                MIN(timestamp) as week_start,
                MAX(timestamp) as week_end
            FROM price_records
            WHERE gpu_model = ? AND timestamp >= ?
            GROUP BY strftime('%Y-%W', timestamp)
            ORDER BY week ASC
        ''', (gpu_model, cutoff))

        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    def get_notification_state(self) -> Dict:
        """Get notification state"""
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT last_notification_date, notification_count_today FROM notification_state WHERE id = 1')

        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                'last_notification_date': row['last_notification_date'],
                'notification_count_today': row['notification_count_today']
            }
        return {'last_notification_date': None, 'notification_count_today': 0}

    def update_notification_state(self, last_date: str, count: int):
        """Update notification state"""
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE notification_state
            SET last_notification_date = ?, notification_count_today = ?
            WHERE id = 1
        ''', (last_date, count))

        conn.commit()
        conn.close()

    def insert_notification(self, timestamp: str, notification_type: str, summary: dict, sent: bool):
        """Insert a notification record"""
        import json
        from decimal import Decimal

        class DecimalEncoder(json.JSONEncoder):
            def default(self, o):
                if isinstance(o, Decimal):
                    return str(o)
                return super().default(o)

        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO notifications (timestamp, notification_type, summary, sent)
            VALUES (?, ?, ?, ?)
        ''', (timestamp, notification_type, json.dumps(summary, cls=DecimalEncoder), sent))

        conn.commit()
        conn.close()
