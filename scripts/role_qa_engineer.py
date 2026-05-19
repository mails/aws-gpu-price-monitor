#!/usr/bin/env python3
"""
资深测试工程师 - 测试用例编写
"""
import argparse
import json
import sys
from datetime import datetime


def generate_test_cases(idea, product_doc, tech_doc):
    """
    作为资深测试工程师，编写完整的测试用例
    """
    app_name = idea.get("app_name")
    app_desc = idea.get("app_description")
    features = idea.get("features", [])

    print("=" * 80)
    print("🧪 资深测试工程师 - 测试用例编写")
    print("=" * 80)
    print()

    # 1. 测试策略
    print("📋 阶段1: 测试策略")
    print("-" * 80)
    test_strategy = define_test_strategy(app_name, app_desc)
    print(f"\n🎯 测试类型: {', '.join(test_strategy['types'])}")
    print(f"📊 测试覆盖率目标: {test_strategy['coverage_target']}")
    print(f"🔄 测试方法: {test_strategy['methodology']}")
    print()

    # 2. 功能测试用例
    print("✅ 阶段2: 功能测试用例")
    print("-" * 80)
    functional_tests = design_functional_tests(app_name, app_desc, product_doc, features)
    for test in functional_tests:
        print(f"\n🔹 用例编号: {test['id']}")
        print(f"   用例名称: {test['name']}")
        print(f"   前置条件: {test['precondition']}")
        print(f"   测试步骤:")
        for i, step in enumerate(test['steps'], 1):
            print(f"      {i}. {step}")
        print(f"   预期结果: {test['expected_result']}")
        print(f"   优先级: {test['priority']}")
    print()

    # 3. 边界测试用例
    print("⚠️  阶段3: 边界测试用例")
    print("-" * 80)
    boundary_tests = design_boundary_tests(app_name, app_desc)
    for test in boundary_tests:
        print(f"\n🔸 {test['name']}")
        print(f"   输入: {test['input']}")
        print(f"   预期: {test['expected']}")
        print(f"   原因: {test['reason']}")
    print()

    # 4. 异常测试用例
    print("❌ 阶段4: 异常测试用例")
    print("-" * 80)
    error_tests = design_error_tests(app_name, app_desc)
    for test in error_tests:
        print(f"\n🔻 {test['scenario']}")
        print(f"   触发条件: {test['trigger']}")
        print(f"   预期处理: {test['handling']}")
    print()

    # 5. UI/UX测试用例
    print("🎨 阶段5: UI/UX测试用例")
    print("-" * 80)
    ui_tests = design_ui_tests(app_name, app_desc)
    for test in ui_tests:
        print(f"\n🖼️  {test['name']}")
        print(f"   检查点: {test['checkpoints']}")
        print(f"   设备覆盖: {test['devices']}")
    print()

    # 6. 性能测试用例
    print("⚡ 阶段6: 性能测试用例")
    print("-" * 80)
    performance_tests = design_performance_tests(app_name, app_desc)
    for test in performance_tests:
        print(f"\n📊 {test['name']}")
        print(f"   指标: {test['metric']}")
        print(f"   目标: {test['target']}")
        print(f"   测试方法: {test['method']}")
    print()

    # 7. 安全测试用例
    print("🔒 阶段7: 安全测试用例")
    print("-" * 80)
    security_tests = design_security_tests(app_name, app_desc)
    for test in security_tests:
        print(f"\n🔐 {test['name']}")
        print(f"   检查点: {test['checkpoints']}")
    print()

    # 整理测试文档
    test_doc = {
        "app_name": app_name,
        "created_at": datetime.now().isoformat(),
        "test_strategy": test_strategy,
        "functional_tests": functional_tests,
        "boundary_tests": boundary_tests,
        "error_tests": error_tests,
        "ui_tests": ui_tests,
        "performance_tests": performance_tests,
        "security_tests": security_tests
    }

    print("✅ 测试用例编写完成！")
    print()

    return test_doc


def define_test_strategy(app_name, app_desc):
    """定义测试策略"""
    return {
        "types": ["功能测试", "边界测试", "异常测试", "UI测试", "性能测试", "安全测试"],
        "coverage_target": "功能覆盖率 > 90%，分支覆盖率 > 80%",
        "methodology": "黑盒测试为主，白盒测试补充",
        "test_automation": "关键路径自动化，手工测试覆盖边缘场景",
        "device_strategy": "主流设备全覆盖，老旧设备抽样测试"
    }


def design_functional_tests(app_name, app_desc, product_doc, features):
    """设计功能测试用例"""
    if "饮水" in app_desc or "water" in app_name.lower():
        return [
            {
                "id": "FT-001",
                "name": "添加饮水记录",
                "precondition": "用户已打开App，进入主界面",
                "steps": [
                    "点击快捷饮水按钮（200ml）",
                    "等待1秒",
                    "观察进度环更新",
                    "检查记录是否出现在列表中"
                ],
                "expected_result": "进度环动画更新显示+200ml，记录正确保存到列表",
                "priority": "P0"
            },
            {
                "id": "FT-002",
                "name": "自定义添加饮水量",
                "precondition": "用户已打开App",
                "steps": [
                    "点击自定义添加按钮（+）",
                    "在弹出的输入框中输入350",
                    "点击确认",
                    "观察记录添加"
                ],
                "expected_result": "自定义量记录添加成功，进度正确更新",
                "priority": "P0"
            },
            {
                "id": "FT-003",
                "name": "删除饮水记录",
                "precondition": "存在至少一条饮水记录",
                "steps": [
                    "在记录列表中找到一条记录",
                    "向左滑动该记录",
                    "点击删除按钮",
                    "确认删除"
                ],
                "expected_result": "记录被删除，进度环相应减少",
                "priority": "P1"
            },
            {
                "id": "FT-004",
                "name": "查看日统计",
                "precondition": "当天有多条饮水记录",
                "steps": [
                    "点击底部'统计'标签",
                    "确认分段控制默认选中'日'",
                    "查看折线图和总饮水量"
                ],
                "expected_result": "显示当天的饮水趋势图和总数据",
                "priority": "P1"
            },
            {
                "id": "FT-005",
                "name": "修改每日目标",
                "precondition": "用户已进入设置页面",
                "steps": [
                    "进入设置页面",
                    "找到'每日目标'设置项",
                    "点击修改目标为2500ml",
                    "返回主界面"
                ],
                "expected_result": "目标更新为2500ml，进度环以新目标计算",
                "priority": "P1"
            },
            {
                "id": "FT-006",
                "name": "设置提醒",
                "precondition": "App有通知权限",
                "steps": [
                    "进入设置页面",
                    "开启'饮水提醒'开关",
                    "设置提醒间隔为60分钟",
                    "等待第一个提醒到来"
                ],
                "expected_result": "按设定间隔收到本地通知提醒",
                "priority": "P1"
            }
        ]
    else:
        return [
            {
                "id": "FT-001",
                "name": "核心功能测试",
                "precondition": "App已安装并打开",
                "steps": [
                    "执行核心操作",
                    "观察结果",
                    "验证数据正确性"
                ],
                "expected_result": "功能正常工作，数据准确",
                "priority": "P0"
            },
            {
                "id": "FT-002",
                "name": "数据持久化测试",
                "precondition": "已添加数据",
                "steps": [
                    "添加数据",
                    "关闭App",
                    "重新打开App",
                    "验证数据存在"
                ],
                "expected_result": "数据正确保存和加载",
                "priority": "P0"
            }
        ]


def design_boundary_tests(app_name, app_desc):
    """设计边界测试用例"""
    if "饮水" in app_desc or "water" in app_name.lower():
        return [
            {
                "name": "添加极小量",
                "input": "输入饮水量为1ml",
                "expected": "允许添加，1ml记录显示",
                "reason": "边界值测试，最小单位"
            },
            {
                "name": "添加极大值",
                "input": "输入饮水量为5000ml",
                "expected": "允许添加，或给出警告",
                "reason": "边界值测试，单次最大量"
            },
            {
                "name": "添加负数",
                "input": "输入饮水量为-100ml",
                "expected": "输入框不接受负数，或显示错误提示",
                "reason": "异常输入处理"
            },
            {
                "name": "添加非数字",
                "input": "输入饮水量为'abc'",
                "expected": "输入框只接受数字，拒绝非数字输入",
                "reason": "输入验证"
            },
            {
                "name": "快速连续点击",
                "input": "1秒内快速点击添加按钮10次",
                "expected": "每次点击都正确记录，防止重复提交",
                "reason": "高频操作测试"
            },
            {
                "name": "目标为0",
                "input": "设置每日目标为0ml",
                "expected": "不允许设置，目标至少为500ml",
                "reason": "业务规则验证"
            }
        ]
    else:
        return [
            {
                "name": "空输入测试",
                "input": "必填字段留空",
                "expected": "显示必填提示",
                "reason": "空值验证"
            },
            {
                "name": "超长输入",
                "input": "输入超过限制的字符数",
                "expected": "自动截断或提示超长",
                "reason": "边界值测试"
            }
        ]


def design_error_tests(app_name, app_desc):
    """设计异常测试用例"""
    return [
        {
            "scenario": "存储空间不足",
            "trigger": "设备存储空间几乎用完时添加数据",
            "handling": "显示存储空间不足提示，允许用户清理数据"
        },
        {
            "scenario": "App被系统终止",
            "trigger": "在添加数据时Home键退出App",
            "handling": "App重启后数据应正确恢复"
        },
        {
            "scenario": "日期跨天",
            "trigger": "在23:59添加记录",
            "handling": "记录应归入新的一天"
        },
        {
            "scenario": "时区切换",
            "trigger": "修改设备时区",
            "handling": "数据应正确显示，不出现时间异常"
        },
        {
            "scenario": "系统语言切换",
            "trigger": "切换App语言",
            "handling": "界面文字正确切换，无乱码"
        }
    ]


def design_ui_tests(app_name, app_desc):
    """设计UI测试用例"""
    return [
        {
            "name": "深色模式测试",
            "checkpoints": "所有界面在深色模式下颜色正确、对比度足够、文字可读",
            "devices": "iPhone 14 Pro, iPhone 14 Pro Max"
        },
        {
            "name": "动态字体测试",
            "checkpoints": "所有文字随系统字体大小调整，无截断或溢出",
            "devices": "iPhone SE (小字体), iPhone 14 (大字体)"
        },
        {
            "name": "横屏布局测试",
            "checkpoints": "横屏模式下布局合理，无显示异常",
            "devices": "iPad Air, iPad Pro"
        },
        {
            "name": "动画流畅度测试",
            "checkpoints": "所有动画达到60fps，无卡顿",
            "devices": "iPhone SE (较老设备)"
        },
        {
            "name": "Haptic反馈测试",
            "checkpoints": "按钮点击和重要操作有正确的触觉反馈",
            "devices": "iPhone 14 Pro (Taptic Engine)"
        }
    ]


def design_performance_tests(app_name, app_desc):
    """设计性能测试用例"""
    return [
        {
            "name": "启动时间测试",
            "metric": "冷启动时间",
            "target": "< 2秒",
            "method": "使用Instruments测量从点击图标到主界面显示"
        },
        {
            "name": "内存占用测试",
            "metric": "正常使用内存",
            "target": "< 80MB",
            "method": "使用Xcode Instruments内存分析"
        },
        {
            "name": "列表滚动测试",
            "metric": "帧率",
            "target": "稳定60fps",
            "method": "滚动1000条记录的列表，观察帧率"
        },
        {
            "name": "大数据库查询",
            "metric": "查询时间",
            "target": "< 100ms",
            "method": "查询包含10000条记录的数据库"
        }
    ]


def design_security_tests(app_name, app_desc):
    """设计安全测试用例"""
    return [
        {
            "name": "数据加密测试",
            "checkpoints": "敏感数据存储使用加密，不以明文形式保存"
        },
        {
            "name": "隐私政策测试",
            "checkpoints": "App包含清晰的隐私政策，符合Apple要求"
        },
        {
            "name": "权限请求测试",
            "checkpoints": "所有权限请求都有清晰的用途说明"
        },
        {
            "name": "第三方SDK检测",
            "checkpoints": "无未声明的数据收集行为"
        }
    ]


def main():
    parser = argparse.ArgumentParser(description="测试用例编写")
    parser.add_argument("--idea", required=True, help="创意JSON文件")
    parser.add_argument("--product", required=True, help="产品文档JSON")
    parser.add_argument("--tech", required=True, help="技术文档JSON")
    parser.add_argument("--output", default="./design/test", help="输出目录")
    args = parser.parse_args()

    with open(args.idea) as f:
        idea = json.load(f)

    with open(args.product) as f:
        product_doc = json.load(f)

    with open(args.tech) as f:
        tech_doc = json.load(f)

    test_doc = generate_test_cases(idea, product_doc, tech_doc)

    import os
    os.makedirs(args.output, exist_ok=True)
    output_file = os.path.join(args.output, f"{idea.get('app_name')}_test.json")

    with open(output_file, "w") as f:
        json.dump(test_doc, f, indent=2, ensure_ascii=False)

    print(f"📄 测试用例文档已保存: {output_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
