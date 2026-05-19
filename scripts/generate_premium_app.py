#!/usr/bin/env python3
"""
付费导向的App创意生成器
不是"功能列表"，而是"让用户掏钱的完整方案"
"""
import json
import random
import sys


# 真正的付费App - 有完整商业逻辑
PREMIUM_APPS = {
    "SocialFocus": {
        "name": "FocusRoom",
        "description": "和朋友视频一起专注工作",
        "hook": "不是一个人战斗，是和朋友一起变强",
        "why_paid": [
            "真实视频陪伴感，免费版只有文字",
            "私人专注室只有Premium能创建",
            "和朋友一起的社交粘性是免费App做不到的"
        ],
        "free_features": [
            "加入公共专注房间",
            "基础番茄钟计时",
            "简单的统计数据"
        ],
        "premium_features": [
            "私人专注室（只有Premium）",
            "视频陪伴模式",
            "高级数据分析",
            "自定义背景音乐",
            "1对1专注挑战"
        ],
        "pricing": "$7.99/月 或 $49.99/年",
        "viral_mechanism": "邀请朋友一起专注，互相监督",
        "retention": "和朋友连续专注天数排行榜",
        "ui_ace": "深色主题，视频通话界面，专注计时大数字",
        "monetization_model": "Freemium + Social锁定功能"
    },
    "AICompanion": {
        "name": "MoodAI",
        "description": "AI情绪健康伴侣",
        "hook": "每天和你对话的心理咨询师，但只要$9.9/月",
        "why_paid": [
            "真实AI对话，不是预设回复",
            "个性化情绪分析报告",
            "比心理咨询师便宜100倍"
        ],
        "free_features": [
            "每日情绪打卡",
            "基础情绪追踪",
            "AI回复有限次"
        ],
        "premium_features": [
            "无限AI对话",
            "深度情绪分析",
            "个性化建议",
            "导出报告",
            "优先AI响应"
        ],
        "pricing": "$9.99/月 或 $59.99/年",
        "viral_mechanism": "情绪报告可以分享到社交媒体",
        "retention": "每日情绪改善追踪， streak机制",
        "ui_ace": "温暖渐变色调，情绪曲线图，AI对话气泡",
        "monetization_model": "Usage-based Freemium"
    },
    "Challenge": {
        "name": "StepWar",
        "description": "和朋友步数PK挑战赛",
        "hook": "让走路变成游戏，赢了还有奖励",
        "why_paid": [
            "只有Premium能创建挑战赛",
            "真实的排行榜竞争",
            "赢了挑战赛获得虚拟货币"
        ],
        "free_features": [
            "基础步数追踪",
            "加入公开挑战",
            "简单统计"
        ],
        "premium_features": [
            "创建私人挑战",
            "邀请朋友PK",
            "高级排行榜",
            "虚拟货币系统",
            "成就徽章"
        ],
        "pricing": "$4.99/月 或 $29.99/年",
        "viral_mechanism": "挑战邀请链接，一键邀请朋友",
        "retention": "每日排行榜竞争，连续挑战 streak",
        "ui_ace": "游戏化界面，排行榜奖杯，步数对比动画",
        "monetization_model": "Freemium + 社交功能锁定"
    },
    "Finance": {
        "name": "SplitSimple",
        "description": "朋友聚会AA收款神器",
        "hook": "再也没有人欠钱不还了",
        "why_paid": [
            "自动计算谁欠谁",
            "一键催款提醒",
            "多货币支持"
        ],
        "free_features": [
            "最多5人分账",
            "基础计算",
            "简单记录"
        ],
        "premium_features": [
            "无限人数分账",
            "自动催款通知",
            "多货币转换",
            "导出Excel",
            "历史记录"
        ],
        "pricing": "$2.99/月 或 $19.99/年",
        "viral_mechanism": "分享分账链接给朋友",
        "retention": "旅行回来还要算钱，每次旅行都会打开",
        "ui_ace": "简洁卡片设计，金额一目了然，催款按钮",
        "monetization_model": "Freemium + 功能限制"
    },
    "Education": {
        "name": "WordJourney",
        "description": "背单词像玩游戏一样上瘾",
        "hook": "每天10分钟，30天背完托福词汇",
        "why_paid": [
            "游戏化学习，停不下来",
            "AI自适应复习，比其他App高效3倍",
            "学完返还奖学金"
        ],
        "free_features": [
            "基础词汇库",
            "每日5个新词",
            "简单复习"
        ],
        "premium_features": [
            "无限词汇库",
            "AI智能复习",
            "奖学金计划",
            "详细学习报告",
            "离线使用"
        ],
        "pricing": "$5.99/月 或 $39.99/年",
        "viral_mechanism": "学习 streak 分享，邀请朋友PK背单词",
        "retention": "奖学金机制，每日任务，连续学习",
        "ui_ace": "游戏化界面，进度条，奖励动画，地图闯关",
        "monetization_model": "Freemium + 学习成果奖金"
    },
    "Health": {
        "name": "SleepPal",
        "description": "AI睡眠分析和催眠师",
        "hook": "睡不着？AI给你讲睡前故事",
        "why_paid": [
            "AI睡前故事，其他App没有",
            "深度睡眠分析报告",
            "个性化催眠音频"
        ],
        "free_features": [
            "基础睡眠追踪",
            "简单统计数据",
            "3个睡前故事"
        ],
        "premium_features": [
            "无限AI睡前故事",
            "深度睡眠分析",
            "个性化催眠方案",
            "鼾声检测",
            "唤醒闹钟"
        ],
        "pricing": "$6.99/月 或 $39.99/年",
        "viral_mechanism": "分享睡眠质量到社交媒体",
        "retention": "每日睡眠改善追踪，睡眠质量分数",
        "ui_ace": "深蓝色夜空主题，星星动画，睡眠曲线",
        "monetization_model": "Freemium + 内容付费"
    }
}


def generate_premium_app():
    """生成能让用户付费的App"""

    apps = list(PREMIUM_APPS.values())
    selected = random.choice(apps)

    # 添加随机后缀
    suffix = random.randint(1000, 9999)
    app_name = selected["name"] + str(suffix)

    return {
        "app_name": app_name,
        "original_name": selected["name"],
        "description": selected["description"],
        "hook": selected["hook"],
        "why_users_will_pay": selected["why_paid"],
        "free_features": selected["free_features"],
        "premium_features": selected["premium_features"],
        "pricing": selected["pricing"],
        "viral_mechanism": selected["viral_mechanism"],
        "retention": selected["retention"],
        "ui_mockup": selected["ui_ace"],
        "monetization_model": selected["monetization_model"],
        "key_insight": f"用户痛点：{selected['description']} | 解决方案：{selected['hook']}"
    }


def main():
    idea = generate_premium_app()

    # Only output JSON for script usage
    print(json.dumps(idea, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    sys.exit(main())
