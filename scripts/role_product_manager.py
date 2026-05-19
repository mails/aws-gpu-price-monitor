#!/usr/bin/env python3
"""
资深产品经理 - 产品设计
"""
import argparse
import json
import sys
from datetime import datetime


def product_design(idea):
    """
    作为资深产品经理，进行完整的产品设计
    """
    app_name = idea.get("app_name")
    app_desc = idea.get("app_description")
    features = idea.get("features", [])

    print("=" * 80)
    print("👔 资深产品经理 - 产品设计")
    print("=" * 80)
    print()

    # 1. 用户痛点分析
    print("📊 阶段1: 用户痛点分析")
    print("-" * 80)
    pain_points = analyze_pain_points(app_name, app_desc)
    for i, pain in enumerate(pain_points, 1):
        print(f"{i}. {pain}")
    print()

    # 2. 目标用户画像
    print("👥 阶段2: 目标用户画像")
    print("-" * 80)
    user_personas = create_user_personas(app_name, app_desc)
    for persona in user_personas:
        print(f"\n👤 {persona['name']}")
        print(f"   年龄: {persona['age']}")
        print(f"   职业: {persona['occupation']}")
        print(f"   痛点: {persona['pain']}")
        print(f"   需求: {persona['need']}")
    print()

    # 3. 产品功能规划
    print("🎯 阶段3: 产品功能规划 (MVP)")
    print("-" * 80)
    mvp_features = define_mvp_features(features)
    print("\n📱 MVP功能 (v1.0):")
    for i, feature in enumerate(mvp_features["mvp"], 1):
        print(f"{i}. {feature['name']}")
        print(f"   描述: {feature['description']}")
        print(f"   优先级: {feature['priority']}")
        print(f"   用户价值: {feature['user_value']}")

    print("\n🚀 后续迭代 (v1.1-v2.0):")
    for i, feature in enumerate(mvp_features["future"], 1):
        print(f"{i}. {feature['name']} - {feature['description']}")
    print()

    # 4. 用户流程设计
    print("🔄 阶段4: 核心用户流程")
    print("-" * 80)
    user_flows = design_user_flows(app_name, app_desc)
    for flow in user_flows:
        print(f"\n📋 {flow['name']}:")
        for step in flow['steps']:
            print(f"   → {step}")
    print()

    # 5. 成功指标定义
    print("📈 阶段5: 成功指标定义")
    print("-" * 80)
    success_metrics = define_success_metrics(app_name)
    for metric in success_metrics:
        print(f"📊 {metric['name']}: {metric['target']}")
        print(f"   测量方式: {metric['measurement']}")
    print()

    # 6. 市场验证假设
    print("🔬 阶段6: 市场验证假设")
    print("-" * 80)
    hypotheses = create_hypotheses(app_name, app_desc)
    for i, hypo in enumerate(hypotheses, 1):
        print(f"{i}. 假设: {hypo['hypothesis']}")
        print(f"   验证方法: {hypo['validation']}")
        print(f"   成功标准: {hypo['success']}")
    print()

    # 整理产品文档
    product_doc = {
        "app_name": app_name,
        "app_description": app_desc,
        "created_at": datetime.now().isoformat(),
        "pain_points": pain_points,
        "user_personas": user_personas,
        "mvp_features": mvp_features,
        "user_flows": user_flows,
        "success_metrics": success_metrics,
        "hypotheses": hypotheses
    }

    print("✅ 产品设计完成！")
    print()

    return product_doc


def analyze_pain_points(app_name, app_desc):
    """分析用户痛点"""
    if "饮水" in app_desc or "water" in app_name.lower():
        return [
            "忘记喝水，每天饮水量不足",
            "没有便捷的记录方式，坚持不下来",
            "缺少数据反馈，不知道自己的饮水规律",
            "提醒方式太生硬，容易引起反感",
            "无法根据个人情况定制目标"
        ]
    elif "习惯" in app_desc or "habit" in app_name.lower():
        return [
            "想要养成好习惯，但总是半途而废",
            "缺少有效的跟踪和反馈机制",
            "没有可视化的进度展示，缺乏成就感",
            "工作生活太忙，忘记坚持",
            "缺乏社交激励，一个人难以坚持"
        ]
    elif "专注" in app_desc or "focus" in app_name.lower() or "pomodoro" in app_name.lower():
        return [
            "工作时容易被各种信息干扰",
            "时间管理混乱，效率低下",
            "缺少科学的工作休息节奏",
            "长时间工作容易疲劳",
            "无法统计专注时长，缺少成就感"
        ]
    elif "任务" in app_desc or "task" in app_name.lower():
        return [
            "待办事项太多，容易遗漏",
            "任务优先级不清晰，不知道先做什么",
            "缺少有效的任务分类和标签管理",
            "完成任务后缺少成就感",
            "跨设备同步不方便"
        ]
    else:
        return [
            "用户需求未被现有产品很好满足",
            "现有产品使用体验不佳",
            "缺少个性化定制功能",
            "数据统计和分析不够直观",
            "用户界面和交互体验有改进空间"
        ]


def create_user_personas(app_name, app_desc):
    """创建用户画像"""
    return [
        {
            "name": "职场新人小明",
            "age": "24岁",
            "occupation": "互联网公司产品经理",
            "pain": "工作忙，生活不规律，想要培养健康习惯",
            "need": "简单易用，不要太复杂，能快速上手"
        },
        {
            "name": "健身达人Lisa",
            "age": "29岁",
            "occupation": "健身教练",
            "pain": "对自己要求高，需要数据化的跟踪和分析",
            "need": "详细的数据统计，图表展示，目标设定"
        },
        {
            "name": "学生党小王",
            "age": "20岁",
            "occupation": "大学生",
            "pain": "自制力差，需要工具帮助提高效率",
            "need": "免费或价格便宜，界面清爽，有激励机制"
        }
    ]


def define_mvp_features(initial_features):
    """定义MVP功能"""
    mvp = []
    future = []

    for i, feature in enumerate(initial_features, 1):
        if i <= 3:
            mvp.append({
                "name": feature,
                "description": f"{feature}的核心功能，满足基础需求",
                "priority": "P0 - 最高",
                "user_value": "高 - 用户必须有这个功能才会使用"
            })
        else:
            future.append({
                "name": feature,
                "description": f"{feature}的高级功能，提升用户体验"
            })

    # 添加一些通用的MVP核心功能
    if len(mvp) < 3:
        mvp.extend([
            {
                "name": "数据记录",
                "description": "核心数据记录功能，简单易用",
                "priority": "P0 - 最高",
                "user_value": "高 - 产品的基础"
            },
            {
                "name": "基础统计",
                "description": "简单的数据展示和统计",
                "priority": "P1 - 高",
                "user_value": "中 - 让用户看到效果"
            }
        ])

    future.extend([
        {"name": "数据导出", "description": "支持CSV/PDF导出"},
        {"name": "云端同步", "description": "iCloud/CloudKit同步"},
        {"name": "小组件", "description": "iOS锁屏/桌面小组件"},
        {"name": "快捷指令", "description": "Siri Shortcuts支持"},
        {"name": "健康数据", "description": "Apple Health集成"}
    ])

    return {"mvp": mvp, "future": future}


def design_user_flows(app_name, app_desc):
    """设计用户流程"""
    if "饮水" in app_desc or "water" in app_name.lower():
        return [
            {
                "name": "首次启动流程",
                "steps": [
                    "欢迎页展示产品价值",
                    "用户设定每日饮水目标",
                    "设置提醒时间和频率",
                    "进入主界面，开始使用"
                ]
            },
            {
                "name": "记录饮水流程",
                "steps": [
                    "点击主界面饮水按钮",
                    "选择饮水量（或自定义）",
                    "确认添加",
                    "看到进度更新，获得即时反馈"
                ]
            },
            {
                "name": "查看统计流程",
                "steps": [
                    "切换到统计标签页",
                    "查看今日/本周/本月数据",
                    "浏览图表和趋势",
                    "获得洞察和建议"
                ]
            }
        ]
    else:
        return [
            {
                "name": "首次启动流程",
                "steps": [
                    "欢迎页介绍产品",
                    "用户进行简单设置",
                    "创建第一个项目/任务",
                    "开始使用核心功能"
                ]
            },
            {
                "name": "核心功能流程",
                "steps": [
                    "打开App进入主界面",
                    "执行核心操作（记录/添加/标记）",
                    "获得即时反馈和更新",
                    "查看进度和统计"
                ]
            }
        ]


def define_success_metrics(app_name):
    """定义成功指标"""
    return [
        {
            "name": "日活跃用户 (DAU)",
            "target": "上线1个月后 DAU > 1000",
            "measurement": "Firebase/第三方统计"
        },
        {
            "name": "次日留存率",
            "target": "> 40%",
            "measurement": "用户登录/打开App统计"
        },
        {
            "name": "7日留存率",
            "target": "> 20%",
            "measurement": "用户活跃度分析"
        },
        {
            "name": "日均使用时长",
            "target": "> 3分钟",
            "measurement": "App使用时间统计"
        },
        {
            "name": "用户评分",
            "target": "App Store评分 > 4.5",
            "measurement": "App Store评价"
        },
        {
            "name": "付费转化率",
            "target": "> 5% (如有付费功能)",
            "measurement": "付费用户数 / 总用户数"
        }
    ]


def create_hypotheses(app_name, app_desc):
    """创建市场验证假设"""
    return [
        {
            "hypothesis": "用户每天会打开App至少2次",
            "validation": "统计日均打开次数",
            "success": "日均打开次数 ≥ 2"
        },
        {
            "hypothesis": "简洁的界面设计会让用户留存率提升20%",
            "validation": "A/B测试不同界面版本",
            "success": "简洁版留存率比复杂版高20%"
        },
        {
            "hypothesis": "数据可视化会增加用户使用时长",
            "validation": "对比有/无图表版本的使用时长",
            "success": "有图表版本使用时长增加30%"
        },
        {
            "hypothesis": "用户愿意为高级功能付费",
            "validation": "推出付费版后观察付费转化率",
            "success": "付费转化率 ≥ 5%"
        }
    ]


def main():
    parser = argparse.ArgumentParser(description="产品设计")
    parser.add_argument("--design", required=True, help="创意JSON文件")
    parser.add_argument("--output", default="./design/product", help="输出目录")
    args = parser.parse_args()

    with open(args.design) as f:
        idea = json.load(f)

    product_doc = product_design(idea)

    # 保存产品文档
    import os
    os.makedirs(args.output, exist_ok=True)
    output_file = os.path.join(args.output, f"{idea.get('app_name')}_product.json")

    with open(output_file, "w") as f:
        json.dump(product_doc, f, indent=2, ensure_ascii=False)

    print(f"📄 产品文档已保存: {output_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
