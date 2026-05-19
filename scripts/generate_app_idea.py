#!/usr/bin/env python3
"""
自动生成App创意和设计方案
"""
import argparse
import json
import random
import datetime
import sys

APP_IDEAS = {
    "Productivity": [
        {"name": "FocusTimer", "description": "专注工作计时器", "features": ["番茄工作法", "任务统计", "白噪音"]},
        {"name": "HabitFlow", "description": "习惯追踪器", "features": ["习惯打卡", "进度图表", "提醒通知"]},
        {"name": "TaskNest", "description": "极简任务管理", "features": ["待办列表", "优先级排序", "标签分类"]},
    ],
    "Utilities": [
        {"name": "ColorPulse", "description": "色彩工具集", "features": ["取色器", "调色板", "渐变生成"]},
        {"name": "UnitWizard", "description": "单位转换器", "features": ["长度转换", "温度转换", "货币换算"]},
        {"name": "QRGenius", "description": "二维码生成器", "features": ["生成QR码", "扫描QR码", "历史记录"]},
    ],
    "Health & Fitness": [
        {"name": "WaterLog", "description": "饮水提醒", "features": ["饮水记录", "目标设定", "提醒通知"]},
        {"name": "StepCounter", "description": "步数追踪", "features": ["步数统计", "运动历史", "成就系统"]},
        {"name": "BreathCycle", "description": "呼吸引导", "features": ["呼吸练习", "冥想指导", "压力检测"]},
    ],
    "Entertainment": [
        {"name": "DiceRoller", "description": "骰子模拟器", "features": ["多面骰子", "自定义骰子", "历史记录"]},
        {"name": "Magic8Ball", "description": "神奇8号球", "features": ["随机回答", " shake感应", "自定义答案"]},
        {"name": "SoundBoard", "description": "音效板", "features": ["多种音效", "收藏音效", "自定义录音"]},
    ]
}

COLORS = [
    "#007AFF", "#5856D6", "#AF52DE", "#FF2D55",
    "#FF9500", "#FFCC00", "#34C759", "#5AC8FA"
]

def generate_app_idea(category):
    """生成App创意"""
    if category not in APP_IDEAS:
        category = random.choice(list(APP_IDEAS.keys()))

    idea = random.choice(APP_IDEAS[category])
    app_name = idea["name"] + str(random.randint(100, 999))

    primary_color = random.choice(COLORS)
    secondary_color = random.choice([c for c in COLORS if c != primary_color])

    return {
        "app_name": app_name,
        "app_description": idea["description"],
        "category": category,
        "features": idea["features"],
        "bundle_id": f"com.autoapp.{app_name.lower()}",
        "version": "1.0.0",
        "primary_color": primary_color,
        "secondary_color": secondary_color,
        "created_at": datetime.datetime.now().isoformat(),
        "minimum_ios_version": "15.0"
    }

def main():
    parser = argparse.ArgumentParser(description="生成App创意")
    parser.add_argument("--category", default="Productivity", help="应用分类")
    args = parser.parse_args()

    design = generate_app_idea(args.category)
    print(json.dumps(design, indent=2, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    sys.exit(main())
