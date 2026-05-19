import plotly.graph_objects as go
import plotly.io as pio
from typing import List, Dict, Optional
from decimal import Decimal
from datetime import datetime, timedelta
import os

# Add project root to path
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import settings


class PriceVisualizer:
    def __init__(self, db):
        self.db = db

    def generate_line_chart(
        self,
        gpu_models: List[str] = None,
        time_dimension: str = 'day',
        max_points: int = 30
    ):
        """Generate price trend line chart"""
        if gpu_models is None:
            gpu_models = list(settings.GPU_MODELS.keys())

        fig = go.Figure()

        colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']

        for idx, model in enumerate(gpu_models):
            if time_dimension == 'day':
                history = self.db.get_daily_aggregated(model, days=max_points)
                x_values = [row['date'] for row in history]
                y_values = [float(row['price']) for row in history]
            else:  # week
                history = self.db.get_weekly_aggregated(model, weeks=max_points)
                x_values = [row['week'] for row in history]
                y_values = [float(row['avg_price']) for row in history]

            if x_values and y_values:
                fig.add_trace(go.Scatter(
                    x=x_values,
                    y=y_values,
                    mode='lines+markers',
                    name=model,
                    line=dict(color=colors[idx % len(colors)], width=2),
                    marker=dict(size=6)
                ))

        fig.update_layout(
            title='AWS GPU 价格趋势 (USD/小时)',
            xaxis_title='时间',
            yaxis_title='价格 (USD/小时)',
            hovermode='x unified',
            template='plotly_white',
            legend=dict(
                yanchor="top",
                y=0.99,
                xanchor="left",
                x=0.01
            )
        )

        return fig

    def save_png(self, fig, output_path: str):
        """Save chart as static PNG image"""
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        pio.write_image(fig, output_path, format='png', width=1200, height=800)

    def save_html(self, fig, output_path: str):
        """Save chart as interactive HTML"""
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        fig.write_html(output_path)

    def get_stats(self, gpu_model: str, days: int = 30) -> Dict:
        """Get statistics: max, min, avg, volatility"""
        history = self.db.get_history(gpu_model, days=days)

        if not history:
            return {}

        prices = [Decimal(str(row['price'])) for row in history]

        if not prices:
            return {}

        max_price = max(prices)
        min_price = min(prices)
        avg_price = sum(prices) / len(prices)

        # Calculate volatility (std dev)
        volatility_percent = 0.0
        if len(prices) >= 2:
            try:
                from statistics import stdev
                volatility = stdev([float(p) for p in prices])
                volatility_percent = (volatility / float(avg_price)) * 100 if avg_price != 0 else 0
            except (ImportError, Exception):
                volatility_percent = 0.0

        # Calculate trend (first vs last)
        trend = Decimal('0')
        if len(prices) >= 2:
            first_price = prices[0]
            last_price = prices[-1]
            trend = ((last_price - first_price) / first_price) * 100 if first_price != 0 else Decimal('0')

        # Get dates for max/min
        max_date = None
        min_date = None
        for row in history:
            if Decimal(str(row['price'])) == max_price and not max_date:
                max_date = row['timestamp'][:10] if 'timestamp' in row else None
            if Decimal(str(row['price'])) == min_price and not min_date:
                min_date = row['timestamp'][:10] if 'timestamp' in row else None

        return {
            'max_price': max_price,
            'max_date': max_date,
            'min_price': min_price,
            'min_date': min_date,
            'avg_price': avg_price,
            'volatility_percent': volatility_percent,
            'trend_percent': trend
        }
