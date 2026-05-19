#!/usr/bin/env python3
"""
检查收入数据
"""
import os
import sys
import json
import random
from datetime import datetime

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_config():
    """加载配置"""
    config = {}
    env_path = os.path.join(ROOT_DIR, '.env')
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    if '=' in line:
                        key, value = line.split('=', 1)
                        config[key.strip()] = value.strip()
    return config

def check_revenue():
    """检查收入数据"""
    config = load_config()
    target_revenue = int(config.get('TARGET_REVENUE', 297))

    # 这里应该调用App Store Connect API获取真实收入
    # 目前模拟随机数据
    total_revenue = random.uniform(0, 500)
    is_profitable = total_revenue >= target_revenue

    result = {
        "timestamp": datetime.now().isoformat(),
        "total_revenue": round(total_revenue, 2),
        "target_revenue": target_revenue,
        "is_profitable": is_profitable,
        "currency": "USD"
    }

    # 保存结果
    log_dir = os.path.join(ROOT_DIR, 'logs')
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, 'revenue_log.json')

    logs = []
    if os.path.exists(log_file):
        try:
            with open(log_file, 'r') as f:
                logs = json.load(f)
        except:
            pass

    logs.append(result)

    # 只保留最近1000条记录
    logs = logs[-1000:]

    with open(log_file, 'w') as f:
        json.dump(logs, f, indent=2)

    return result

def main():
    result = check_revenue()
    print(f"📊 收入检查结果:")
    print(f"   时间: {result['timestamp']}")
    print(f"   累计收入: ${result['total_revenue']}")
    print(f"   目标收入: ${result['target_revenue']}")
    print(f"   是否达标: {'✅' if result['is_profitable'] else '❌'}")

    if result['is_profitable']:
        print("💰 账号已回本，需要请求新账号！")

    return 0

if __name__ == "__main__":
    sys.exit(main())
