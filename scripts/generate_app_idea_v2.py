#!/usr/bin/env python3
"""
改进版创意生成器 - 包含市场分析和付费潜力评估
"""
import argparse
import json
import random
import datetime
import sys

# 经过市场验证的App创意库 - 欧美市场热门分类
MARKET_VALIDATED_IDEAS = {
    "Productivity": [
        {
            "name": "FocusPomodoro",
            "description": "番茄工作法计时器",
            "features": ["番茄钟计时", "任务统计", "白噪音背景", "专注模式"],
            "monetization": "freemium",
            "market_score": 85,
            "reasons": ["欧美用户效率意识强", "番茄工作法认知度高", "可通过去广告和高级功能变现"]
        },
        {
            "name": "HabitTrackerPro",
            "description": "习惯养成追踪器",
            "features": ["习惯打卡", " streak统计", "提醒通知", "数据分析"],
            "monetization": "subscription",
            "market_score": 82,
            "reasons": ["自我提升是欧美热门趋势", "订阅模式接受度高", "用户粘性强"]
        },
        {
            "name": "TaskNinja",
            "description": "极简任务管理",
            "features": ["待办列表", "优先级排序", "标签分类", "快捷操作"],
            "monetization": "freemium",
            "market_score": 78,
            "reasons": ["任务管理是刚需", "极简设计受欢迎", "可通过高级功能变现"]
        }
    ],
    "Health & Fitness": [
        {
            "name": "WaterRemind",
            "description": "智能饮水提醒",
            "features": ["饮水记录", "目标设定", "智能提醒", "健康统计"],
            "monetization": "freemium",
            "market_score": 88,
            "reasons": ["健康意识普及", "使用频率高", "付费意愿强"]
        },
        {
            "name": "StepWise",
            "description": "步数挑战与奖励",
            "features": ["步数统计", "每日挑战", "成就系统", "社交分享"],
            "monetization": "ads + iap",
            "market_score": 80,
            "reasons": ["游戏化元素增加粘性", "社交分享带来增长", "广告变现稳定"]
        },
        {
            "name": "BreathCalm",
            "description": "呼吸冥想引导",
            "features": ["呼吸练习", "冥想指导", "压力检测", "放松音乐"],
            "monetization": "subscription",
            "market_score": 90,
            "reasons": ["心理健康受重视", "订阅模式成熟", "用户付费意愿高"]
        }
    ],
    "Utilities": [
        {
            "name": "ColorCraft",
            "description": "专业色彩工具",
            "features": ["取色器", "调色板", "渐变生成", "色彩搭配"],
            "monetization": "one_time_purchase",
            "market_score": 75,
            "reasons": ["设计师和开发者刚需", "一次付费模式简单", "用户群体明确"]
        },
        {
            "name": "UnitMaster",
            "description": "全能单位转换器",
            "features": ["长度转换", "温度转换", "货币换算", "自定义单位"],
            "monetization": "freemium",
            "market_score": 72,
            "reasons": ["工具类应用需求稳定", "可通过去广告变现", "下载量通常较高"]
        },
        {
            "name": "QRGenius",
            "description": "二维码全能工具",
            "features": ["生成QR码", "扫描QR码", "历史记录", "自定义样式"],
            "monetization": "freemium",
            "market_score": 70,
            "reasons": ["实用工具", "使用场景多", "下载量可观"]
        }
    ],
    "Entertainment": [
        {
            "name": "DiceKing",
            "description": "专业骰子模拟器",
            "features": ["多面骰子", "自定义骰子", "历史统计", "精美动画"],
            "monetization": "ads + iap",
            "market_score": 65,
            "reasons": ["桌游爱好者群体", "下载量尚可", "变现能力中等"]
        },
        {
            "name": "Magic8BallPro",
            "description": "神奇8号球答案",
            "features": ["随机回答", "摇动感应", "自定义答案", "精美设计"],
            "monetization": "one_time_purchase",
            "market_score": 60,
            "reasons": ["娱乐性强", "病毒传播潜力", "但用户留存较低"]
        },
        {
            "name": "SoundFXBoard",
            "description": "趣味音效板",
            "features": ["多种音效", "收藏音效", "自定义录音", "快捷播放"],
            "monetization": "ads",
            "market_score": 58,
            "reasons": ["娱乐用途", "下载量可能较高", "但付费意愿低"]
        }
    ]
}

# 付费潜力评估标准
MONETIZATION_POTENTIAL = {
    "very_high": {"min_score": 85, "description": "非常高的付费潜力，强烈推荐开发"},
    "high": {"min_score": 75, "description": "高付费潜力，推荐开发"},
    "medium": {"min_score": 65, "description": "中等付费潜力，可以尝试"},
    "low": {"min_score": 0, "description": "低付费潜力，建议放弃或重新设计"}
}


def evaluate_market_potential(idea):
    """评估创意的市场潜力"""
    score = idea.get("market_score", 50)

    if score >= 85:
        return "very_high", score
    elif score >= 75:
        return "high", score
    elif score >= 65:
        return "medium", score
    else:
        return "low", score


def generate_app_idea(category=None, avoid_names=None):
    """生成App创意 - 改进版 - 确保不重复"""
    if avoid_names is None:
        avoid_names = []

    # 收集所有创意及其评分
    all_ideas = []
    for cat_ideas in MARKET_VALIDATED_IDEAS.values():
        all_ideas.extend(cat_ideas)

    # 过滤掉要避免的名字
    available_ideas = [idea for idea in all_ideas if idea["name"] not in avoid_names]

    # 如果所有创意都被过滤了，重置
    if not available_ideas:
        available_ideas = all_ideas

    # 使用时间作为额外随机种子，确保每次不同
    import time
    random.seed(int(time.time() * 1000) % 1000000)

    # 使用权重随机，高分创意更可能被选中
    weights = [idea.get("market_score", 50) for idea in available_ideas]
    selected_idea = random.choices(available_ideas, weights=weights, k=1)[0]

    # 找出这个创意属于哪个分类
    selected_category = None
    for cat_name, cat_ideas in MARKET_VALIDATED_IDEAS.items():
        if selected_idea in cat_ideas:
            selected_category = cat_name
            break
    if not selected_category:
        selected_category = category or "Productivity"

    # 添加随机后缀避免重名（使用更大的随机范围）
    suffix = random.randint(1000, 9999)
    app_name = selected_idea["name"] + str(suffix)

    # 评估市场潜力
    potential_level, potential_score = evaluate_market_potential(selected_idea)
    potential_info = MONETIZATION_POTENTIAL[potential_level]

    return {
        "app_name": app_name,
        "original_name": selected_idea["name"],
        "app_description": selected_idea["description"],
        "category": selected_category,
        "features": selected_idea["features"],
        "monetization": selected_idea["monetization"],
        "bundle_id": f"com.autoapp.{app_name.lower()}",
        "version": "1.0.0",
        "created_at": datetime.datetime.now().isoformat(),
        "minimum_ios_version": "15.0",
        "market_analysis": {
            "market_score": potential_score,
            "potential_level": potential_level,
            "potential_description": potential_info["description"],
            "market_reasons": selected_idea.get("reasons", []),
            "target_market": "US & EU",
            "recommended": potential_score >= 70
        }
    }


def main():
    parser = argparse.ArgumentParser(description="生成App创意 - 改进版")
    parser.add_argument("--category", help="应用分类 (可选)")
    parser.add_argument("--min-score", type=int, default=70,
                        help="最低市场分数阈值 (默认70)")
    args = parser.parse_args()

    max_attempts = 10
    for attempt in range(max_attempts):
        design = generate_app_idea(args.category)

        score = design["market_analysis"]["market_score"]
        if score >= args.min_score:
            print(json.dumps(design, indent=2, ensure_ascii=False))
            return 0

    # 如果10次都没找到足够好的，返回最后一个
    print(json.dumps(design, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
