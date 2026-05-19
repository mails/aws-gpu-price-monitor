#!/usr/bin/env python3
"""
资深UI交互工程师 - UI设计
"""
import argparse
import json
import sys
from datetime import datetime


def ui_design(idea, product_doc):
    """
    作为资深UI交互工程师，进行完整的UI设计
    """
    app_name = idea.get("app_name")
    app_desc = idea.get("app_description")

    print("=" * 80)
    print("🎨 资深UI交互工程师 - UI设计")
    print("=" * 80)
    print()

    # 1. 设计系统定义
    print("🎯 阶段1: 设计系统定义")
    print("-" * 80)
    design_system = define_design_system(app_name, app_desc)
    print(f"\n📱 应用: {app_name}")
    print(f"🎨 设计风格: {design_system['style']}")
    print(f"🌈 主色调: {design_system['colors']['primary']}")
    print(f"⚪ 次色调: {design_system['colors']['secondary']}")
    print(f"🖋️  字体: {design_system['typography']}")
    print()

    # 2. 主要界面设计
    print("📐 阶段2: 主要界面设计")
    print("-" * 80)
    screens = design_screens(app_name, app_desc, product_doc)
    for screen in screens:
        print(f"\n📱 {screen['name']}")
        print(f"   布局: {screen['layout']}")
        print("   组件:")
        for component in screen['components']:
            print(f"      • {component}")
        print(f"   交互: {screen['interaction']}")
    print()

    # 3. 导航设计
    print("🧭 阶段3: 导航设计")
    print("-" * 80)
    navigation = design_navigation(app_name, app_desc)
    print(f"\n导航模式: {navigation['pattern']}")
    print(f"主要标签: {', '.join(navigation['tabs'])}")
    print()

    # 4. 动效设计
    print("✨ 阶段4: 动效设计")
    print("-" * 80)
    animations = design_animations(app_name, app_desc)
    for anim in animations:
        print(f"\n🎬 {anim['name']}")
        print(f"   类型: {anim['type']}")
        print(f"   时长: {anim['duration']}")
        print(f"   使用场景: {anim['use_case']}")
    print()

    # 5. 响应式设计
    print("📱 阶段5: 响应式设计")
    print("-" * 80)
    responsive = design_responsive(app_name, app_desc)
    print(f"\n支持设备: {', '.join(responsive['devices'])}")
    print(f"屏幕方向: {', '.join(responsive['orientations'])}")
    print(f"暗黑模式: {'✅ 支持' if responsive['dark_mode'] else '❌ 不支持'}")
    print()

    # 6. 可访问性设计
    print("♿ 阶段6: 可访问性设计")
    print("-" * 80)
    accessibility = design_accessibility(app_name, app_desc)
    print(f"\nVoiceOver: {'✅ 支持' if accessibility['voiceover'] else '❌ 不支持'}")
    print(f"动态字体: {'✅ 支持' if accessibility['dynamic_type'] else '❌ 不支持'}")
    print(f"对比度: {accessibility['contrast']}")
    print()

    # 整理UI文档
    ui_doc = {
        "app_name": app_name,
        "created_at": datetime.now().isoformat(),
        "design_system": design_system,
        "screens": screens,
        "navigation": navigation,
        "animations": animations,
        "responsive": responsive,
        "accessibility": accessibility
    }

    print("✅ UI设计完成！")
    print()

    return ui_doc


def define_design_system(app_name, app_desc):
    """定义设计系统"""
    # 根据App类型选择设计风格
    if "饮水" in app_desc or "water" in app_name.lower():
        return {
            "style": "清新简约 - 水元素风格",
            "colors": {
                "primary": "#007AFF",
                "secondary": "#5AC8FA",
                "background": "#FFFFFF",
                "surface": "#F8FAFF",
                "text": "#1D1D1F",
                "accent": "#007AFF",
                "success": "#34C759",
                "warning": "#FF9500",
                "error": "#FF3B30"
            },
            "typography": "SF Pro - iOS系统字体",
            "spacing": "8px栅格系统",
            "border_radius": "12px",
            "shadows": "iOS 16风格柔和阴影"
        }
    elif "习惯" in app_desc or "habit" in app_name.lower():
        return {
            "style": "活力激励 - 渐变色风格",
            "colors": {
                "primary": "#FF9500",
                "secondary": "#FFCC00",
                "background": "#FFFFFF",
                "surface": "#FFF8F0",
                "text": "#1D1D1F",
                "accent": "#FF9500",
                "success": "#34C759",
                "warning": "#FF9500",
                "error": "#FF3B30"
            },
            "typography": "SF Pro - iOS系统字体",
            "spacing": "8px栅格系统",
            "border_radius": "16px",
            "shadows": "活力风格阴影"
        }
    elif "专注" in app_desc or "focus" in app_name.lower() or "pomodoro" in app_name.lower():
        return {
            "style": "极简专注 - 暗色模式优先",
            "colors": {
                "primary": "#5856D6",
                "secondary": "#AF52DE",
                "background": "#000000",
                "surface": "#1C1C1E",
                "text": "#FFFFFF",
                "accent": "#5856D6",
                "success": "#30D158",
                "warning": "#FFD60A",
                "error": "#FF453A"
            },
            "typography": "SF Pro - iOS系统字体",
            "spacing": "8px栅格系统",
            "border_radius": "20px",
            "shadows": "暗色模式阴影"
        }
    else:
        return {
            "style": "现代简约 - iOS 16风格",
            "colors": {
                "primary": "#007AFF",
                "secondary": "#34C759",
                "background": "#FFFFFF",
                "surface": "#F2F2F7",
                "text": "#1D1D1F",
                "accent": "#007AFF",
                "success": "#34C759",
                "warning": "#FF9500",
                "error": "#FF3B30"
            },
            "typography": "SF Pro - iOS系统字体",
            "spacing": "8px栅格系统",
            "border_radius": "12px",
            "shadows": "iOS 16标准阴影"
        }


def design_screens(app_name, app_desc, product_doc):
    """设计主要界面"""
    if "饮水" in app_desc or "water" in app_name.lower():
        return [
            {
                "name": "主界面 - 今日饮水",
                "layout": "垂直滚动 + 卡片式布局",
                "components": [
                    "顶部状态栏（日期、周几）",
                    "大卡片：今日进度环 + 已饮水量/目标",
                    "快捷按钮：常用饮水量（200ml, 350ml, 500ml）",
                    "自定义添加按钮",
                    "今日饮水记录列表",
                    "底部标签导航"
                ],
                "interaction": "点击卡片添加，长按自定义，滑动删除记录"
            },
            {
                "name": "统计界面",
                "layout": "分段控制 + 图表展示",
                "components": [
                    "分段控制（日/周/月/年）",
                    "趋势折线图",
                    "完成率柱状图",
                    "关键数据卡片",
                    "洞察和建议区域"
                ],
                "interaction": "切换时间段查看，点击数据点看详情"
            },
            {
                "name": "设置界面",
                "layout": "分组列表样式",
                "components": [
                    "个人信息组（目标、性别、体重）",
                    "提醒设置组（开关、时间、频率）",
                    "外观设置组（主题、颜色）",
                    "数据管理组（导出、备份）",
                    "关于组（版本、反馈）"
                ],
                "interaction": "标准列表交互，开关即时生效"
            }
        ]
    else:
        return [
            {
                "name": "主界面",
                "layout": "垂直布局 + 卡片式",
                "components": [
                    "顶部标题区域",
                    "核心功能区域",
                    "数据展示区域",
                    "快捷操作按钮",
                    "底部导航"
                ],
                "interaction": "点击、长按、滑动等标准手势"
            },
            {
                "name": "统计界面",
                "layout": "图表 + 列表",
                "components": [
                    "时间分段控制",
                    "数据可视化图表",
                    "关键指标卡片",
                    "详细列表"
                ],
                "interaction": "切换时间周期，查看详情"
            },
            {
                "name": "设置界面",
                "layout": "分组列表",
                "components": [
                    "偏好设置组",
                    "通知设置组",
                    "数据管理组",
                    "关于组"
                ],
                "interaction": "标准iOS设置界面交互"
            }
        ]


def design_navigation(app_name, app_desc):
    """设计导航"""
    if "饮水" in app_desc or "water" in app_name.lower():
        return {
            "pattern": "UITabBarController - 底部标签栏",
            "tabs": ["今日", "统计", "设置"],
            "icons": ["drop.fill", "chart.bar.fill", "gearshape.fill"],
            "haptic_feedback": True
        }
    else:
        return {
            "pattern": "UITabBarController - 底部标签栏",
            "tabs": ["首页", "统计", "设置"],
            "icons": ["house.fill", "chart.bar.fill", "gearshape.fill"],
            "haptic_feedback": True
        }


def design_animations(app_name, app_desc):
    """设计动效"""
    return [
        {
            "name": "进度环动画",
            "type": "CAShapeLayer - 路径动画",
            "duration": "0.5s",
            "use_case": "添加记录后更新进度环"
        },
        {
            "name": "卡片入场动画",
            "type": "Spring - 弹簧动画",
            "duration": "0.6s",
            "use_case": "界面加载时卡片依次出现"
        },
        {
            "name": "按钮点击反馈",
            "type": "Scale - 缩放动画",
            "duration": "0.1s",
            "use_case": "按钮点击时的缩放反馈"
        },
        {
            "name": "转场动画",
            "type": "Custom - 自定义转场",
            "duration": "0.35s",
            "use_case": "界面之间的切换"
        },
        {
            "name": "成就庆祝动画",
            "type": "Particle - 粒子效果",
            "duration": "2s",
            "use_case": "达成目标时的庆祝效果"
        }
    ]


def design_responsive(app_name, app_desc):
    """响应式设计"""
    return {
        "devices": ["iPhone SE", "iPhone 14", "iPhone 14 Pro", "iPhone 14 Pro Max", "iPad"],
        "orientations": ["竖屏", "横屏"],
        "dark_mode": True,
        "dynamic_type": True,
        "layout_adaptation": "Auto Layout + Size Classes"
    }


def design_accessibility(app_name, app_desc):
    """可访问性设计"""
    return {
        "voiceover": True,
        "dynamic_type": True,
        "contrast": "WCAG AA级标准",
        "reduce_motion": "支持减弱动画选项",
        "voice_control": "支持语音控制",
        "switch_control": "支持切换控制"
    }


def main():
    parser = argparse.ArgumentParser(description="UI设计")
    parser.add_argument("--idea", required=True, help="创意JSON文件")
    parser.add_argument("--product", required=True, help="产品文档JSON")
    parser.add_argument("--output", default="./design/ui", help="输出目录")
    args = parser.parse_args()

    with open(args.idea) as f:
        idea = json.load(f)

    with open(args.product) as f:
        product_doc = json.load(f)

    ui_doc = ui_design(idea, product_doc)

    import os
    os.makedirs(args.output, exist_ok=True)
    output_file = os.path.join(args.output, f"{idea.get('app_name')}_ui.json")

    with open(output_file, "w") as f:
        json.dump(ui_doc, f, indent=2, ensure_ascii=False)

    print(f"📄 UI文档已保存: {output_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
