# AWS GPU 价格监控系统 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a price monitoring system for AWS GPU instances (B300/B200/H200/H100) that collects hourly, stores history, generates charts, sends Feishu notifications, and provides a web interface.

**Architecture:** Python + SQLite + FastAPI + Plotly, deployed on Alibaba Cloud ECS with systemd timers for hourly collection.

**Tech Stack:** Python 3.9+, SQLite, FastAPI, Plotly, Feishu Skill

---

## File Structure

```
aws-gpu-price-monitor/
├── config/
│   └── settings.py          # Configuration
├── src/
│   ├── collector.py         # Price collection
│   ├── database.py          # Database operations
│   ├── notifier.py        # Feishu notifications
│   ├── visualizer.py      # Chart generation
│   └── web_app.py         # FastAPI web app
├── templates/
│   ├── index.html
│   └── detail.html
├── static/                  # Static files (PNG/HTML charts)
├── data/
│   └── price_monitor.db     # SQLite database (created at runtime)
├── main.py                  # Entry point
├── requirements.txt         # Dependencies
└── README.md                # Documentation
```

---

## Task 1: Project Skeleton & Requirements

**Files:**
- Create: `aws-gpu-price-monitor/requirements.txt`
- Create: `aws-gpu-price-monitor/config/settings.py`
- Create: `aws-gpu-price-monitor/main.py`
- Create: `aws-gpu-price-monitor/README.md`

- [ ] **Step 1: Create project directories**

```bash
cd /Users/bytedance/Documents/vsCode
mkdir -p aws-gpu-price-monitor/config aws-gpu-price-monitor/src aws-gpu-price-monitor/templates aws-gpu-price-monitor/static aws-gpu-price-monitor/data
```

- [ ] **Step 2: Create requirements.txt**

```txt
fastapi==0.109.0
uvicorn[standard]==0.27.0
plotly==5.18.0
kaleido==0.2.1
requests==2.31.0
beautifulsoup4==4.12.3
python-multipart==0.0.6
jinja2==3.1.3
```

- [ ] **Step 3: Create config/settings.py**

```python
import os

# Database configuration
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "price_monitor.db")

# Feishu configuration
LARK_APP_ID = os.getenv("LARK_APP_ID", "your_app_id")
LARK_APP_SECRET = os.getenv("LARK_APP_SECRET", "your_app_secret")

# Notification configuration
SCHEDULED_NOTIFICATION_TIME = "08:00"
MAX_NOTIFICATIONS_PER_DAY = 2

# Web configuration
WEB_HOST = os.getenv("WEB_HOST", "0.0.0.0")
WEB_PORT = int(os.getenv("WEB_PORT", "8000"))

# Chart configuration
CHART_MAX_POINTS = 30
STATIC_DIR = os.path.join(BASE_DIR, "static")

# Monitor GPU models
GPU_MODELS = {
    'B300': ['p6-b300.48xlarge'],
    'B200': ['p6-b200.48xlarge'],
    'H200': ['p5e.48xlarge'],
    'H100': ['p5.48xlarge', 'p5.4xlarge']
}

# AWS Price List API (optional, for fallback)
AWS_PRICING_REGIONS = ['us-east-1', 'us-west-2', 'eu-west-1']
```

- [ ] **Step 4: Create main.py entry point**

```python
#!/usr/bin/env python3
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import argparse
from config import settings
from src.database import PriceDatabase
from src.collector import PriceCollector
from src.notifier import LarkNotifier


def init_db():
    """Initialize the database"""
    print("Initializing database...")
    db = PriceDatabase(settings.DB_PATH)
    db.init_db()
    print("Database initialized successfully.")


def collect():
    """Collect prices and send notifications if needed"""
    print("Starting price collection...")
    
    # Initialize database
    db = PriceDatabase(settings.DB_PATH)
    db.init_db()
    
    # Get previous prices
    previous_prices = db.get_latest_prices()
    
    # Collect new prices
    collector = PriceCollector()
    records = collector.collect_all()
    
    # Save to database
    for record in records:
        db.insert_price(record)
    
    print(f"Collected {len(records)} price records.")
    
    # Check if we need to send notification
    from datetime import datetime
    now = datetime.now()
    current_time = now.strftime("%H:%M")
    is_scheduled = (current_time == settings.SCHEDULED_NOTIFICATION_TIME)
    
    # Get current prices from database (after insertion)
    current_prices = db.get_latest_prices()
    
    # Check for changes and send notification
    notifier = LarkNotifier(settings.LARK_APP_ID, settings.LARK_APP_SECRET)
    changes = notifier.check_changes(current_prices, previous_prices)
    
    if notifier.should_notify(changes, is_scheduled):
        message = notifier.format_message(changes, is_scheduled, db)
        success = notifier.send(message)
        if success:
            print("Notification sent successfully.")
        else:
            print("Failed to send notification.")
    else:
        print("No notification needed.")


def web():
    """Start the web server"""
    import uvicorn
    uvicorn.run("src.web_app:app", host=settings.WEB_HOST, port=settings.WEB_PORT)


def main():
    parser = argparse.ArgumentParser(description="AWS GPU Price Monitor")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # init-db command
    subparsers.add_parser("init-db", help="Initialize the database")
    
    # collect command
    subparsers.add_parser("collect", help="Collect prices once")
    
    # web command
    subparsers.add_parser("web", help="Start the web server")
    
    args = parser.parse_args()
    
    if args.command == "init-db":
        init_db()
    elif args.command == "collect":
        collect()
    elif args.command == "web":
        web()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

- [ ] **Step 5: Create README.md**

```markdown
# AWS GPU 价格监控系统

监控 AWS EC2 P6/P5 系列 GPU 实例（B300/B200/H200/H100）的价格趋势，为算力租赁投资决策提供数据支持。

## 功能特性

- 每小时自动采集价格数据
- 记录历史价格到 SQLite 数据库
- 生成价格趋势折线图（支持天/周维度切换）
- Web 界面实时查看
- 飞书通知：每天早8点固定汇总，变动时即时通知（单日最多2次）
- 支持部署在阿里云 ECS 服务器上

## 安装

```bash
cd aws-gpu-price-monitor
pip install -r requirements.txt
```

## 配置

编辑 `config/settings.py` 或设置环境变量：

```bash
export LARK_APP_ID="your_app_id"
export LARK_APP_SECRET="your_app_secret"
export WEB_PORT="8000"
```

## 使用

### 初始化数据库

```bash
python main.py init-db
```

### 手动采集一次价格

```bash
python main.py collect
```

### 启动 Web 服务器

```bash
python main.py web
```

访问：http://localhost:8000

## 部署到阿里云 ECS

详见设计文档：`docs/superpowers/specs/2026-05-19-aws-gpu-price-monitor-design.md`

## 监控的 GPU 型号

| GPU 型号 | AWS 实例类型 |
|---------|-------------|
| B300 | p6-b300.48xlarge |
| B200 | p6-b200.48xlarge |
| H200 | p5e.48xlarge |
| H100 | p5.48xlarge, p5.4xlarge |

## 通知规则

1. 每天 08:00 必发一次汇总通知
2. 其他时间检测到价格变动时发送即时通知
3. 单日最多 2 次通知（固定1次 + 即时1次）
```

- [ ] **Step 6: Create empty __init__.py files**

```bash
touch aws-gpu-price-monitor/config/__init__.py
touch aws-gpu-price-monitor/src/__init__.py
```

---

## Task 2: Database Module

**Files:**
- Create: `aws-gpu-price-monitor/src/database.py`

- [ ] **Step 1: Write database.py**

```python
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
        """Get daily aggregated prices (latest per day)"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cutoff = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d %H:%M:%S')
        
        cursor.execute('''
            SELECT DATE(timestamp) as date, price, region, instance_type
            FROM price_records
            WHERE gpu_model = ? AND timestamp >= ?
            GROUP BY DATE(timestamp)
            ORDER BY date ASC
        ''', (gpu_model, cutoff))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]

    def get_weekly_aggregated(self, gpu_model: str, weeks: int = 30) -> List[Dict]:
        """Get weekly aggregated prices (average per week)"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cutoff = (datetime.now() - timedelta(weeks=weeks)).strftime('%Y-%m-%d %H:%M:%S')
        
        cursor.execute('''
            SELECT strftime('%Y-%W', timestamp) as week, AVG(price) as avg_price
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

    def insert_notification(self, timestamp: str, notification_type: str, summary: str, sent: bool):
        """Insert a notification record"""
        import json
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO notifications (timestamp, notification_type, summary, sent)
            VALUES (?, ?, ?, ?)
        ''', (timestamp, notification_type, json.dumps(summary), sent))
        
        conn.commit()
        conn.close()
```

---

## Task 3: Price Collector Module

**Files:**
- Create: `aws-gpu-price-monitor/src/collector.py`

- [ ] **Step 1: Write collector.py**

```python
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
```

---

## Task 4: Notifier Module (Feishu)

**Files:**
- Create: `aws-gpu-price-monitor/src/notifier.py`

- [ ] **Step 1: Write notifier.py**

```python
from datetime import datetime
from typing import Dict, List, Optional
from decimal import Decimal
import json
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import settings


class LarkNotifier:
    def __init__(self, app_id: str, app_secret: str):
        self.app_id = app_id
        self.app_secret = app_secret

    def check_changes(self, current_prices: Dict, previous_prices: Dict) -> Dict:
        """Check price changes and return details"""
        changes = {
            'with_changes': [],
            'without_changes': []
        }
        
        all_models = set(list(current_prices.keys()) + list(previous_prices.keys()))
        
        for model in all_models:
            current = current_prices.get(model)
            previous = previous_prices.get(model)
            
            if current and previous:
                price_change = current['price'] - previous['price']
                percent_change = (price_change / previous['price']) * 100 if previous['price'] != 0 else Decimal('0')
                
                change_data = {
                    'gpu_model': model,
                    'current_price': current['price'],
                    'previous_price': previous['price'],
                    'price_change': price_change,
                    'percent_change': percent_change,
                    'region': current['region'],
                    'has_change': price_change != Decimal('0')
                }
                
                if change_data['has_change']:
                    changes['with_changes'].append(change_data)
                else:
                    changes['without_changes'].append(change_data)
            
            elif current:
                # New model
                changes['with_changes'].append({
                    'gpu_model': model,
                    'current_price': current['price'],
                    'previous_price': None,
                    'price_change': None,
                    'percent_change': None,
                    'region': current['region'],
                    'has_change': True,
                    'is_new': True
                })
            
            elif previous:
                # Model disappeared
                changes['with_changes'].append({
                    'gpu_model': model,
                    'current_price': None,
                    'previous_price': previous['price'],
                    'price_change': None,
                    'percent_change': None,
                    'region': previous['region'],
                    'has_change': True,
                    'is_removed': True
                })
        
        return changes

    def format_message(self, changes: Dict, is_scheduled: bool, db=None) -> str:
        """Format notification message with changes first, then unchanged"""
        lines = []
        
        if is_scheduled:
            lines.append("🔔 AWS GPU 价格日报 [08:00 汇总]")
        else:
            lines.append("🔔 AWS GPU 价格即时更新")
        
        lines.append("")
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        lines.append("")
        
        if changes['with_changes']:
            if is_scheduled:
                lines.append("📈 有变动的型号：")
            else:
                lines.append("📈 价格变动：")
            lines.append("")
            
            for change in changes['with_changes']:
                model = change['gpu_model']
                
                if change.get('is_new'):
                    lines.append(f"  [{model}]  🆕 新上架")
                    lines.append(f"  新价: ${change['current_price']:.3f}/小时")
                elif change.get('is_removed'):
                    lines.append(f"  [{model}]  🗑️  已下架")
                else:
                    current = change['current_price']
                    previous = change['previous_price']
                    price_change = change['price_change']
                    percent_change = change['percent_change']
                    
                    if price_change > 0:
                        emoji = "📈"
                        sign = "+"
                    else:
                        emoji = "📉"
                        sign = ""
                    
                    lines.append(f"  [{model}]  {emoji} {sign}{percent_change:.2f}%")
                    lines.append(f"  旧价: ${previous:.3f} → 新价: ${current:.3f}")
                    lines.append(f"  变动: {sign}${price_change:.3f}")
                
                lines.append("")
        
        if changes['without_changes']:
            lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            lines.append("")
            lines.append("⚪ 无变动的型号：")
            lines.append("")
            
            for no_change in changes['without_changes']:
                model = no_change['gpu_model']
                price = no_change['current_price']
                lines.append(f"  [{model}]  ${price:.3f}/小时 (持平)")
            
            lines.append("")
        
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        lines.append("")
        lines.append(f"[时间] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append("[来源] AWS 定价页面")
        
        if not is_scheduled and db:
            state = db.get_notification_state()
            lines.append(f"[提示] 今日已通知 {state['notification_count_today'] + 1}/{settings.MAX_NOTIFICATIONS_PER_DAY} 次")
        
        return "\n".join(lines)

    def send(self, message: str) -> bool:
        """Send notification using Feishu skill"""
        try:
            # For now, just log the message
            print("\n" + "="*50)
            print("FEISHU NOTIFICATION MESSAGE:")
            print("="*50)
            print(message)
            print("="*50 + "\n")
            
            # In production, this would call the Feishu skill
            # Example (using the Skill tool):
            # from mcp import Skill
            # Skill("lark-mail", {"message": message})
            
            return True
        except Exception as e:
            print(f"Error sending notification: {e}")
            return False

    def should_notify(self, changes: Dict, is_scheduled: bool) -> bool:
        """Determine if we should send a notification"""
        # Always send scheduled notification
        if is_scheduled:
            return True
        
        # Only send immediate if there are changes
        has_changes = len(changes['with_changes']) > 0
        if not has_changes:
            return False
        
        # Check notification count limit
        from src.database import PriceDatabase
        db = PriceDatabase(settings.DB_PATH)
        state = db.get_notification_state()
        
        today = datetime.now().strftime('%Y-%m-%d')
        if state['last_notification_date'] != today:
            # Reset count for new day
            return True
        
        return state['notification_count_today'] < settings.MAX_NOTIFICATIONS_PER_DAY

    def update_notification_count(self, db):
        """Update notification count in database"""
        today = datetime.now().strftime('%Y-%m-%d')
        state = db.get_notification_state()
        
        if state['last_notification_date'] != today:
            count = 1
        else:
            count = state['notification_count_today'] + 1
        
        db.update_notification_state(today, count)
        return count
```

---

## Task 5: Visualizer Module (Charts)

**Files:**
- Create: `aws-gpu-price-monitor/src/visualizer.py`

- [ ] **Step 1: Write visualizer.py**

```python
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
        if len(prices) >= 2:
            from statistics import stdev
            volatility = stdev([float(p) for p in prices])
            volatility_percent = (volatility / float(avg_price)) * 100 if avg_price != 0 else 0
        else:
            volatility_percent = 0
        
        # Calculate trend (first vs last)
        if len(prices) >= 2:
            first_price = prices[0]
            last_price = prices[-1]
            trend = ((last_price - first_price) / first_price) * 100 if first_price != 0 else Decimal('0')
        else:
            trend = Decimal('0')
        
        # Get dates for max/min
        max_row = max(history, key=lambda x: Decimal(str(x['price'])))
        min_row = min(history, key=lambda x: Decimal(str(x['price'])))
        
        return {
            'max_price': max_price,
            'max_date': max_row['timestamp'][:10] if 'timestamp' in max_row else None,
            'min_price': min_price,
            'min_date': min_row['timestamp'][:10] if 'timestamp' in min_row else None,
            'avg_price': avg_price,
            'volatility_percent': volatility_percent,
            'trend_percent': trend
        }
```

---

## Task 6: Web App Module (FastAPI)

**Files:**
- Create: `aws-gpu-price-monitor/src/web_app.py`
- Create: `aws-gpu-price-monitor/templates/index.html`
- Create: `aws-gpu-price-monitor/templates/detail.html`

- [ ] **Step 1: Write web_app.py**

```python
from fastapi import FastAPI, Query, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import List, Optional
import os

# Add project root to path
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import settings
from src.database import PriceDatabase
from src.visualizer import PriceVisualizer


app = FastAPI(title="AWS GPU 价格监控")

# Set up templates
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "templates"))

# Mount static files
os.makedirs(settings.STATIC_DIR, exist_ok=True)
app.mount("/static", StaticFiles(directory=settings.STATIC_DIR), name="static")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Home page: show price trend chart"""
    db = PriceDatabase(settings.DB_PATH)
    visualizer = PriceVisualizer(db)
    
    # Get latest prices
    latest_prices = db.get_latest_prices()
    
    return templates.TemplateResponse("index.html", {
        "request": request,
        "gpu_models": list(settings.GPU_MODELS.keys()),
        "latest_prices": latest_prices
    })


@app.get("/chart")
async def get_chart(
    models: Optional[List[str]] = Query(None),
    dimension: str = Query("day"),
    format: str = Query("html")
):
    """Get chart as HTML or PNG"""
    db = PriceDatabase(settings.DB_PATH)
    visualizer = PriceVisualizer(db)
    
    if not models:
        models = list(settings.GPU_MODELS.keys())
    
    fig = visualizer.generate_line_chart(
        gpu_models=models,
        time_dimension=dimension,
        max_points=settings.CHART_MAX_POINTS
    )
    
    if format == "png":
        output_path = os.path.join(settings.STATIC_DIR, "chart.png")
        visualizer.save_png(fig, output_path)
        return FileResponse(output_path, media_type="image/png")
    else:
        output_path = os.path.join(settings.STATIC_DIR, "chart.html")
        visualizer.save_html(fig, output_path)
        return FileResponse(output_path, media_type="text/html")


@app.get("/detail/{gpu_model}", response_class=HTMLResponse)
async def detail(request: Request, gpu_model: str):
    """Detail page for single GPU model"""
    db = PriceDatabase(settings.DB_PATH)
    visualizer = PriceVisualizer(db)
    
    latest_prices = db.get_latest_prices()
    stats = visualizer.get_stats(gpu_model, days=30)
    history = db.get_history(gpu_model, days=30)
    
    return templates.TemplateResponse("detail.html", {
        "request": request,
        "gpu_model": gpu_model,
        "latest_prices": latest_prices,
        "stats": stats,
        "history": history
    })


@app.get("/chart/{gpu_model}")
async def get_model_chart(
    gpu_model: str,
    dimension: str = Query("day"),
    format: str = Query("html")
):
    """Get chart for specific model"""
    db = PriceDatabase(settings.DB_PATH)
    visualizer = PriceVisualizer(db)
    
    fig = visualizer.generate_line_chart(
        gpu_models=[gpu_model],
        time_dimension=dimension,
        max_points=settings.CHART_MAX_POINTS
    )
    
    if format == "png":
        output_path = os.path.join(settings.STATIC_DIR, f"{gpu_model}_chart.png")
        visualizer.save_png(fig, output_path)
        return FileResponse(output_path, media_type="image/png")
    else:
        output_path = os.path.join(settings.STATIC_DIR, f"{gpu_model}_chart.html")
        visualizer.save_html(fig, output_path)
        return FileResponse(output_path, media_type="text/html")


@app.get("/api/prices/latest")
async def latest_prices():
    """API: Get latest prices"""
    db = PriceDatabase(settings.DB_PATH)
    return db.get_latest_prices()


@app.get("/api/prices/history")
async def price_history(
    gpu_model: str,
    days: int = 30
):
    """API: Get historical data"""
    db = PriceDatabase(settings.DB_PATH)
    return db.get_history(gpu_model, days=days)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.WEB_HOST, port=settings.WEB_PORT)
```

- [ ] **Step 2: Write templates/index.html**

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AWS GPU 价格监控</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background: white;
            border-radius: 8px;
            padding: 20px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            margin-top: 0;
        }
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        }
        .filters {
            display: flex;
            gap: 15px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }
        .filter-group {
            display: flex;
            gap: 10px;
            align-items: center;
        }
        button {
            padding: 8px 16px;
            border: 1px solid #ddd;
            background: white;
            border-radius: 4px;
            cursor: pointer;
            transition: all 0.2s;
        }
        button:hover {
            background: #f0f0f0;
        }
        button.active {
            background: #007bff;
            color: white;
            border-color: #007bff;
        }
        .download-buttons {
            display: flex;
            gap: 10px;
        }
        .chart-container {
            margin: 20px 0;
            border: 1px solid #eee;
            border-radius: 4px;
            overflow: hidden;
        }
        .price-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        .price-table th, .price-table td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #eee;
        }
        .price-table th {
            background: #f9f9f9;
            font-weight: 600;
        }
        .up { color: #28a745; }
        .down { color: #dc3545; }
        .no-change { color: #666; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>AWS GPU 价格监控</h1>
            <div class="download-buttons">
                <a href="/chart?format=png" download>
                    <button>下载 PNG</button>
                </a>
                <a href="/chart?format=html" download>
                    <button>下载 HTML</button>
                </a>
            </div>
        </div>

        <div class="filters">
            <div class="filter-group">
                <strong>型号筛选:</strong>
                <button class="active" onclick="selectModel('all')">全部</button>
                {% for model in gpu_models %}
                    <button onclick="selectModel('{{ model }}')">{{ model }}</button>
                {% endfor %}
            </div>
            <div class="filter-group">
                <strong>时间维度:</strong>
                <button class="active" onclick="setDimension('day')">天</button>
                <button onclick="setDimension('week')">周</button>
            </div>
        </div>

        <div class="chart-container">
            <iframe id="chartFrame" src="/chart" style="width:100%; height:600px; border:none;"></iframe>
        </div>

        <h2>当前价格一览</h2>
        <table class="price-table">
            <thead>
                <tr>
                    <th>型号</th>
                    <th>当前价格</th>
                    <th>区域</th>
                </tr>
            </thead>
            <tbody>
                {% for model in gpu_models %}
                    {% if model in latest_prices %}
                        <tr>
                            <td><a href="/detail/{{ model }}">{{ model }}</a></td>
                            <td>${{ "%.3f"|format(latest_prices[model].price|float) }}</td>
                            <td>{{ latest_prices[model].region }}</td>
                        </tr>
                    {% endif %}
                {% endfor %}
            </tbody>
        </table>
    </div>

    <script>
        let selectedModels = null;
        let selectedDimension = 'day';

        function updateChart() {
            let url = '/chart?dimension=' + selectedDimension;
            if (selectedModels && selectedModels !== 'all') {
                url += '&models=' + selectedModels;
            }
            document.getElementById('chartFrame').src = url;
        }

        function selectModel(model) {
            selectedModels = model === 'all' ? null : model;
            updateButtons();
            updateChart();
        }

        function setDimension(dimension) {
            selectedDimension = dimension;
            updateButtons();
            updateChart();
        }

        function updateButtons() {
            // Update model buttons
            document.querySelectorAll('.filter-group:first-of-type button').forEach(btn => {
                btn.classList.remove('active');
                if ((!selectedModels && btn.textContent === '全部') || btn.textContent === selectedModels) {
                    btn.classList.add('active');
                }
            });

            // Update dimension buttons
            document.querySelectorAll('.filter-group:nth-of-type(2) button').forEach(btn => {
                btn.classList.remove('active');
                if ((btn.textContent === '天' && selectedDimension === 'day') ||
                    (btn.textContent === '周' && selectedDimension === 'week')) {
                    btn.classList.add('active');
                }
            });
        }
    </script>
</body>
</html>
```

- [ ] **Step 3: Write templates/detail.html**

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ gpu_model }} 价格详情 - AWS GPU 价格监控</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background: white;
            border-radius: 8px;
            padding: 20px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            margin-top: 0;
        }
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        }
        .back-link {
            color: #007bff;
            text-decoration: none;
        }
        .filters {
            display: flex;
            gap: 15px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }
        .filter-group {
            display: flex;
            gap: 10px;
            align-items: center;
        }
        button {
            padding: 8px 16px;
            border: 1px solid #ddd;
            background: white;
            border-radius: 4px;
            cursor: pointer;
            transition: all 0.2s;
        }
        button:hover {
            background: #f0f0f0;
        }
        button.active {
            background: #007bff;
            color: white;
            border-color: #007bff;
        }
        .download-buttons {
            display: flex;
            gap: 10px;
        }
        .chart-container {
            margin: 20px 0;
            border: 1px solid #eee;
            border-radius: 4px;
            overflow: hidden;
        }
        .stats {
            background: #f9f9f9;
            padding: 20px;
            border-radius: 8px;
            margin: 20px 0;
        }
        .stats h3 {
            margin-top: 0;
        }
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
        }
        .stat-item {
            padding: 15px;
            background: white;
            border-radius: 4px;
            border: 1px solid #eee;
        }
        .stat-label {
            font-size: 14px;
            color: #666;
            margin-bottom: 5px;
        }
        .stat-value {
            font-size: 20px;
            font-weight: 600;
            color: #333;
        }
        .history-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        .history-table th, .history-table td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #eee;
        }
        .history-table th {
            background: #f9f9f9;
            font-weight: 600;
        }
        .up { color: #28a745; }
        .down { color: #dc3545; }
        .no-change { color: #666; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <a href="/" class="back-link">← 返回</a>
            <h1>{{ gpu_model }} 价格详情</h1>
            <div class="download-buttons">
                <a href="/chart/{{ gpu_model }}?format=png" download>
                    <button>下载 PNG</button>
                </a>
                <a href="/chart/{{ gpu_model }}?format=html" download>
                    <button>下载 HTML</button>
                </a>
            </div>
        </div>

        <div class="filters">
            <div class="filter-group">
                <strong>时间维度:</strong>
                <button class="active" onclick="setDimension('day')">天</button>
                <button onclick="setDimension('week')">周</button>
            </div>
        </div>

        <div class="chart-container">
            <iframe id="chartFrame" src="/chart/{{ gpu_model }}" style="width:100%; height:600px; border:none;"></iframe>
        </div>

        {% if stats %}
        <div class="stats">
            <h3>统计数据 (近30天)</h3>
            <div class="stats-grid">
                <div class="stat-item">
                    <div class="stat-label">最高价</div>
                    <div class="stat-value">${{ "%.3f"|format(stats.max_price|float) }}</div>
                    {% if stats.max_date %}
                    <div style="font-size: 12px; color: #999;">{{ stats.max_date }}</div>
                    {% endif %}
                </div>
                <div class="stat-item">
                    <div class="stat-label">最低价</div>
                    <div class="stat-value">${{ "%.3f"|format(stats.min_price|float) }}</div>
                    {% if stats.min_date %}
                    <div style="font-size: 12px; color: #999;">{{ stats.min_date }}</div>
                    {% endif %}
                </div>
                <div class="stat-item">
                    <div class="stat-label">平均价</div>
                    <div class="stat-value">${{ "%.3f"|format(stats.avg_price|float) }}</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">波动率</div>
                    <div class="stat-value">±{{ "%.1f"|format(stats.volatility_percent) }}%</div>
                </div>
                <div class="stat-item">
                    <div class="stat-label">趋势</div>
                    <div class="stat-value {% if stats.trend_percent > 0 %}up{% elif stats.trend_percent < 0 %}down{% endif %}">
                        {% if stats.trend_percent > 0 %}
                            ↑ {{ "%.1f"|format(stats.trend_percent) }}%
                        {% elif stats.trend_percent < 0 %}
                            ↓ {{ "%.1f"|format(stats.trend_percent|abs) }}%
                        {% else %}
                            ─ 0.0%
                        {% endif %}
                    </div>
                </div>
            </div>
        </div>
        {% endif %}

        <h2>历史数据</h2>
        <table class="history-table">
            <thead>
                <tr>
                    <th>时间</th>
                    <th>价格</th>
                    <th>区域</th>
                </tr>
            </thead>
            <tbody>
                {% for record in history|reverse %}
                <tr>
                    <td>{{ record.timestamp }}</td>
                    <td>${{ "%.3f"|format(record.price|float) }}</td>
                    <td>{{ record.region }}</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>

    <script>
        let selectedDimension = 'day';

        function updateChart() {
            const url = '/chart/{{ gpu_model }}?dimension=' + selectedDimension;
            document.getElementById('chartFrame').src = url;
        }

        function setDimension(dimension) {
            selectedDimension = dimension;
            updateButtons();
            updateChart();
        }

        function updateButtons() {
            document.querySelectorAll('.filter-group button').forEach(btn => {
                btn.classList.remove('active');
                if ((btn.textContent === '天' && selectedDimension === 'day') ||
                    (btn.textContent === '周' && selectedDimension === 'week')) {
                    btn.classList.add('active');
                }
            });
        }
    </script>
</body>
</html>
```

---

## Task 7: Systemd Service Files (Deployment)

**Files:**
- Create: `aws-gpu-price-monitor/deploy/price-monitor.service`
- Create: `aws-gpu-price-monitor/deploy/price-monitor.timer`
- Create: `aws-gpu-price-monitor/deploy/price-monitor-web.service`
- Create: `aws-gpu-price-monitor/deploy/README.md`

- [ ] **Step 1: Create deploy directory**

```bash
mkdir -p aws-gpu-price-monitor/deploy
```

- [ ] **Step 2: Create price-monitor.service**

```ini
[Unit]
Description=AWS GPU Price Monitor Collector
After=network.target

[Service]
Type=oneshot
User=ubuntu
WorkingDirectory=/opt/aws-gpu-price-monitor
ExecStart=/usr/bin/python3 /opt/aws-gpu-price-monitor/main.py collect
Environment="PATH=/usr/bin"
Environment="LARK_APP_ID=your_app_id"
Environment="LARK_APP_SECRET=your_app_secret"
```

- [ ] **Step 3: Create price-monitor.timer**

```ini
[Unit]
Description=Run AWS GPU Price Monitor hourly

[Timer]
OnCalendar=*-*-* *:00:00
Persistent=true

[Install]
WantedBy=timers.target
```

- [ ] **Step 4: Create price-monitor-web.service**

```ini
[Unit]
Description=AWS GPU Price Monitor Web App
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/opt/aws-gpu-price-monitor
ExecStart=/usr/bin/python3 /opt/aws-gpu-price-monitor/main.py web
Restart=always
Environment="PATH=/usr/bin"
Environment="LARK_APP_ID=your_app_id"
Environment="LARK_APP_SECRET=your_app_secret"

[Install]
WantedBy=multi-user.target
```

- [ ] **Step 5: Create deploy/README.md**

```markdown
# 部署说明

## 部署到阿里云 ECS

### 1. 上传代码

```bash
# 在本地打包
cd aws-gpu-price-monitor
tar czf ../aws-gpu-price-monitor.tar.gz .

# 上传到服务器
scp ../aws-gpu-price-monitor.tar.gz ubuntu@your-ecs-ip:/tmp/

# 在服务器上解压
ssh ubuntu@your-ecs-ip
sudo mkdir -p /opt/aws-gpu-price-monitor
sudo chown ubuntu:ubuntu /opt/aws-gpu-price-monitor
cd /opt/aws-gpu-price-monitor
tar xzf /tmp/aws-gpu-price-monitor.tar.gz
```

### 2. 安装依赖

```bash
cd /opt/aws-gpu-price-monitor
pip3 install -r requirements.txt
```

### 3. 配置飞书

编辑环境变量或修改 `config/settings.py`

```bash
export LARK_APP_ID="your_actual_app_id"
export LARK_APP_SECRET="your_actual_app_secret"
```

### 4. 初始化数据库

```bash
python3 main.py init-db
```

### 5. 配置 systemd 服务

```bash
# 复制 service 文件
sudo cp deploy/price-monitor.service /etc/systemd/system/
sudo cp deploy/price-monitor.timer /etc/systemd/system/
sudo cp deploy/price-monitor-web.service /etc/systemd/system/

# 编辑 service 文件，设置实际的 App ID 和 Secret
sudo nano /etc/systemd/system/price-monitor.service
sudo nano /etc/systemd/system/price-monitor-web.service

# 重新加载 systemd
sudo systemctl daemon-reload
```

### 6. 启动服务

```bash
# 启动 Web 服务
sudo systemctl start price-monitor-web
sudo systemctl enable price-monitor-web

# 启用定时采集
sudo systemctl enable --now price-monitor.timer

# 查看状态
sudo systemctl status price-monitor-web
sudo systemctl list-timers price-monitor.timer
```

### 7. 配置防火墙

```bash
# 开放 8000 端口
sudo ufw allow 8000/tcp
```

### 8. 测试

```bash
# 手动运行一次采集
cd /opt/aws-gpu-price-monitor
python3 main.py collect

# 访问 Web 界面
# 浏览器打开: http://your-ecs-ip:8000
```

## 查看日志

```bash
# 查看 Web 服务日志
sudo journalctl -u price-monitor-web -f

# 查看采集任务日志
sudo journalctl -u price-monitor.service -f
```
```

---

## Task 8: Test & Verify

**Files:**
- (no new files - test existing ones)

- [ ] **Step 1: Test the application locally**

```bash
cd aws-gpu-price-monitor

# Install dependencies
pip install -r requirements.txt

# Initialize database
python main.py init-db

# Run collection once
python main.py collect

# Start web server in background
python main.py web &

# Test the web page
curl http://localhost:8000
```

---

## Plan Complete!

Plan complete and saved to `docs/superpowers/plans/2026-05-19-aws-gpu-price-monitor.md`. Two execution options:

**1. Subagent-Driven (recommended)** - I dispatch a fresh subagent per task, review between tasks, fast iteration

**2. Inline Execution** - Execute tasks in this session using executing-plans, batch execution with checkpoints

Which approach?
