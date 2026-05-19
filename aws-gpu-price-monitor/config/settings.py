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
