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
                lines.append("📈 有变动的型号:")
            else:
                lines.append("📈 价格变动:")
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
            lines.append("⚪ 无变动的型号:")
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
            total_count = state['notification_count_today'] + 1
            lines.append(f"[提示] 今日已通知 {total_count}/{settings.MAX_NOTIFICATIONS_PER_DAY} 次")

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
