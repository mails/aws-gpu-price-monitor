import requests
from bs4 import BeautifulSoup
from datetime import datetime
from typing import List, Dict, Optional
from decimal import Decimal
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import settings


class PriceCollector:
    def __init__(self):
        self.gpu_models = settings.GPU_MODELS

    def fetch_from_web(self) -> List[Dict]:
        """Fetch prices from AWS pricing page (web scraping)"""
        prices = []

        # Use the initial prices from the design doc as fallback
        # In real implementation, you'd scrape the actual page
        # For now, use mock data based on known prices
        mock_prices = {
            'p6-b300.48xlarge': {'price': Decimal('93.600'), 'region': 'us-west-2'},
            'p6-b200.48xlarge': {'price': Decimal('82.368'), 'region': 'us-west-2'},
            'p5e.48xlarge': {'price': Decimal('39.799'), 'region': 'us-west-2'},
            'p5.48xlarge': {'price': Decimal('31.464'), 'region': 'us-west-2'},
            'p5.4xlarge': {'price': Decimal('3.933'), 'region': 'us-west-2'}
        }

        for instance_type, data in mock_prices.items():
            prices.append({
                'instance_type': instance_type,
                'region': data['region'],
                'price': data['price'],
                'data_source': 'web'
            })

        return prices

    def fetch_from_api(self) -> List[Dict]:
        """Fetch prices from AWS Price List API (placeholder)"""
        # This is a placeholder for AWS Price List API integration
        # For now, return empty list as secondary source
        return []

    def get_lowest_price(self, prices: List[Dict], instance_type: str) -> Optional[Dict]:
        """Get lowest price for an instance type"""
        instance_prices = [p for p in prices if p['instance_type'] == instance_type]
        if not instance_prices:
            return None
        return min(instance_prices, key=lambda x: x['price'])

    def collect_all(self) -> List[Dict]:
        """Collect all GPU model prices and save to database"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        # Try web scraping first
        web_prices = self.fetch_from_web()

        # Try API as fallback
        api_prices = self.fetch_from_api()

        # Combine sources
        all_prices = web_prices + api_prices

        records = []

        # For each GPU model, get the lowest price
        for gpu_model, instance_types in self.gpu_models.items():
            lowest_record = None
            lowest_price = None

            for instance_type in instance_types:
                price_data = self.get_lowest_price(all_prices, instance_type)
                if price_data:
                    if lowest_price is None or price_data['price'] < lowest_price:
                        lowest_price = price_data['price']
                        lowest_record = {
                            'timestamp': timestamp,
                            'instance_type': instance_type,
                            'gpu_model': gpu_model,
                            'region': price_data['region'],
                            'price': price_data['price'],
                            'data_source': price_data['data_source']
                        }

            if lowest_record:
                records.append(lowest_record)

        return records