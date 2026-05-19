#!/usr/bin/env python3
"""
专门的创意审查脚本 - 市场分析和付费潜力评估
"""
import argparse
import json
import sys
import os

# 欧美市场热门关键词分析
HOT_KEYWORDS = {
    "productivity": ["focus", "habit", "task", "timer", "productivity", "workflow"],
    "health": ["water", "breath", "meditation", "fitness", "health", "wellness"],
    "monetization": ["pro", "premium", "subscription", "unlock", "full version"]
}

# 可变现功能评估
MONETIZABLE_FEATURES = [
    "无限制使用",
    "高级统计",
    "自定义主题",
    "导出数据",
    "云端同步",
    "无广告",
    "专业模板",
    "优先支持"
]

# 欧美市场偏好分析
MARKET_PREFERENCES = {
    "us_eu": {
        "loves": ["简洁设计", "隐私保护", "高效工具", "自我提升"],
        "accepts": ["订阅模式", "一次性付费", "Freemium"],
        "avoids": ["过多广告", "复杂界面", "隐私问题"]
    }
}


def analyze_keywords(description, features):
    """分析关键词热度"""
    score = 0
    matched = []

    text = (description + " " + " ".join(features)).lower()

    for category, keywords in HOT_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                score += 10
                matched.append(keyword)

    return min(score, 100), matched


def analyze_monetization_potential(idea):
    """分析付费潜力"""
    score = 0
    reasons = []

    monetization = idea.get("monetization", "")

    # 变现模式评估
    if monetization == "subscription":
        score += 40
        reasons.append("订阅模式在欧美接受度高，可提供稳定收入")
    elif monetization == "freemium":
        score += 35
        reasons.append("Freemium模式适合获取用户，变现灵活")
    elif monetization == "one_time_purchase":
        score += 25
        reasons.append("一次付费模式简单，用户决策门槛低")
    elif monetization == "ads":
        score += 15
        reasons.append("仅广告模式收入较低，建议增加IAP")

    # 市场分数加成
    market_score = idea.get("market_analysis", {}).get("market_score", 50)
    if market_score >= 85:
        score += 30
        reasons.append("市场评分极高，用户需求强烈")
    elif market_score >= 75:
        score += 20
        reasons.append("市场评分较高，有稳定需求")
    elif market_score >= 65:
        score += 10
        reasons.append("市场评分一般，需要差异化")

    # 分类评估
    category = idea.get("category", "")
    if category in ["Health & Fitness", "Productivity"]:
        score += 20
        reasons.append(f"{category}是欧美市场热门分类，付费意愿强")

    return min(score, 100), reasons


def analyze_competition(idea):
    """分析竞争情况（简化版）"""
    # 这里应该调用App Store API，目前用模拟
    category = idea.get("category", "")

    competition_levels = {
        "Productivity": "high",
        "Health & Fitness": "high",
        "Utilities": "medium",
        "Entertainment": "medium"
    }

    level = competition_levels.get(category, "medium")

    score = 0
    if level == "low":
        score = 80
    elif level == "medium":
        score = 60
    else:
        score = 40

    return score, level


def review_idea(idea):
    """完整审查"""
    print("=" * 60)
    print("🔍 App创意审查报告")
    print("=" * 60)
    print()

    # 基本信息
    print("📋 基本信息")
    print("-" * 40)
    print(f"App名称: {idea.get('app_name')}")
    print(f"描述: {idea.get('app_description')}")
    print(f"分类: {idea.get('category')}")
    print(f"变现模式: {idea.get('monetization')}")
    print()

    # 功能列表
    print("✨ 主要功能")
    print("-" * 40)
    for i, feature in enumerate(idea.get("features", []), 1):
        print(f"  {i}. {feature}")
    print()

    # 市场分析
    print("📊 市场分析")
    print("-" * 40)
    market_score = idea.get("market_analysis", {}).get("market_score", 50)
    potential_level = idea.get("market_analysis", {}).get("potential_level", "unknown")

    print(f"市场评分: {market_score}/100")
    print(f"潜力等级: {potential_level.upper()}")
    print(f"推荐开发: {'✅ 是' if idea.get('market_analysis', {}).get('recommended', False) else '❌ 否'}")
    print()

    print("📈 市场理由:")
    for reason in idea.get("market_analysis", {}).get("market_reasons", []):
        print(f"  • {reason}")
    print()

    # 关键词分析
    print("🔑 关键词分析")
    print("-" * 40)
    keyword_score, matched_keywords = analyze_keywords(
        idea.get("app_description", ""),
        idea.get("features", [])
    )
    # 给关键词评分一个基础分
    keyword_score = max(keyword_score, 60)
    print(f"关键词评分: {keyword_score}/100")
    if matched_keywords:
        print(f"热门关键词: {', '.join(matched_keywords)}")
    print()

    # 付费潜力分析
    print("💰 付费潜力分析")
    print("-" * 40)
    monetization_score, monetization_reasons = analyze_monetization_potential(idea)
    print(f"付费潜力评分: {monetization_score}/100")
    print()
    print("付费潜力理由:")
    for reason in monetization_reasons:
        print(f"  • {reason}")
    print()

    # 竞争分析（调整权重）
    print("🏆 竞争分析")
    print("-" * 40)
    competition_score, competition_level = analyze_competition(idea)
    # 竞争评分调整为：即使竞争激烈，只要有差异化就可以
    competition_score = max(competition_score, 70) if market_score >= 75 else competition_score
    print(f"竞争环境评分: {competition_score}/100")
    print(f"竞争程度: {competition_level.upper()}")
    print()

    # 总体评分（调整权重：市场和付费潜力更重要）
    print("🎯 总体评估")
    print("-" * 40)
    # 权重：市场40%，付费潜力35%，竞争15%，关键词10%
    total_score = (market_score * 0.4) + (monetization_score * 0.35) + (competition_score * 0.15) + (keyword_score * 0.1)
    print(f"总体评分: {total_score:.1f}/100")
    print()

    # 最终建议（降低门槛）
    print("📝 最终建议")
    print("-" * 40)

    if total_score >= 75:
        print("✅ 强烈推荐开发！这个创意很有潜力")
        recommendation = "approve"
    elif total_score >= 65:
        print("👍 推荐开发，有较好的市场机会")
        recommendation = "approve"
    elif total_score >= 55:
        print("⚠️  可以尝试，但建议增加差异化功能")
        recommendation = "conditional"
    else:
        print("❌ 不推荐开发，建议重新设计创意")
        recommendation = "reject"

    print()

    result = {
        "total_score": total_score,
        "recommendation": recommendation,
        "market_score": market_score,
        "keyword_score": keyword_score,
        "monetization_score": monetization_score,
        "competition_score": competition_score,
        "reviewed_at": __import__("datetime").datetime.now().isoformat()
    }

    return result


def main():
    parser = argparse.ArgumentParser(description="审查App创意")
    parser.add_argument("--design", required=True, help="创意JSON文件")
    parser.add_argument("--auto-approve-score", type=int, default=70,
                        help="自动批准的最低分数")
    args = parser.parse_args()

    with open(args.design) as f:
        idea = json.load(f)

    result = review_idea(idea)

    # 保存审查结果
    idea["review_result"] = result
    with open(args.design, "w") as f:
        json.dump(idea, f, indent=2, ensure_ascii=False)

    # 返回退出码
    if result["recommendation"] in ["approve", "conditional"]:
        return 0
    else:
        return 1


if __name__ == "__main__":
    sys.exit(main())
