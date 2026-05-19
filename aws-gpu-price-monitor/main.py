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
            notifier.update_notification_count(db)
            db.insert_notification(
                timestamp=now.strftime('%Y-%m-%d %H:%M:%S'),
                notification_type='scheduled' if is_scheduled else 'immediate',
                summary=changes,
                sent=success
            )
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
