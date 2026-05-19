#!/usr/bin/env python3
"""
🎯 iOS Premium App Builder - 无人值守iOS App自动化系统
======================================================

这个系统通过以下步骤自动化创建App:

1. 苏格拉底式提问 - 了解用户需求和创意
2. 产品设计生成 - 创建完整的产品设计文档
3. 欧美市场适配 - 确保符合西方用户习惯
4. App Store信息生成 - 输出所有上架所需的文案

Usage:
    python3 main.py --interactive    # 交互式问答
    python3 main.py --auto          # 完全自动生成
    python3 main.py --idea "你的App想法"  # 基于想法生成
"""

import json
import os
import sys
from datetime import datetime

# ==================== 苏格拉底式提问模块 ====================

class SocraticQuestioner:
    """
    苏格拉底式提问 - 通过递进式问题深入了解用户需求
    """

    # 第一轮：基础问题
    PHASE1_QUESTIONS = [
        {
            "id": "app_type",
            "question": "你想创建什么类型的App？（例如：工具类、社交类、娱乐类、教育类）",
            "key": "app_type"
        },
        {
            "id": "main_problem",
            "question": "用户使用这个App要解决的主要问题是什么？",
            "key": "main_problem"
        },
        {
            "id": "target_user",
            "question": "你的目标用户是谁？（年龄、职业、兴趣）",
            "key": "target_user"
        },
        {
            "id": "differentiation",
            "question": "与现有App相比，你的App有什么独特之处？",
            "key": "differentiation"
        },
        {
            "id": "monetization",
            "question": "你希望通过什么方式赚钱？（一次性购买、订阅、广告）",
            "key": "monetization"
        }
    ]

    # 第二轮：深入问题（根据第一轮回答生成）
    PHASE2_QUESTIONS = [
        {
            "id": "viral_mechanism",
            "question": "用户会如何向朋友分享这个App？（分享截图、内容创作、邀请奖励）",
            "key": "viral_mechanism"
        },
        {
            "id": "retention",
            "question": "如何让用户持续使用而不是用一次就删除？",
            "key": "retention"
        },
        {
            "id": "competition",
            "question": "如果大公司（如Facebook、Google）也做了类似功能，你的App能生存吗？为什么？",
            "key": "competition"
        },
        {
            "id": "uniqueness",
            "question": "用一个词或一句话概括你的App的核心价值主张",
            "key": "unique_value"
        },
        {
            "id": "success_metric",
            "question": "你如何衡量这个App的成功？（用户数、收入、评分）",
            "key": "success_metric"
        }
    ]

    def __init__(self):
        self.answers = {}

    def ask_phase1(self):
        """第一轮提问"""
        print("\n" + "="*60)
        print("🎯 第一阶段：了解你的App创意")
        print("="*60)

        for q in self.PHASE1_QUESTIONS:
            print(f"\n🤔 {q['question']}")
            answer = input("   你的回答: ").strip()
            self.answers[q['key']] = answer

    def ask_phase2(self):
        """第二轮深入提问"""
        print("\n" + "="*60)
        print("🎯 第二阶段：深入了解产品策略")
        print("="*60)

        for q in self.PHASE2_QUESTIONS:
            print(f"\n🤔 {q['question']}")
            answer = input("   你的回答: ").strip()
            self.answers[q['key']] = answer

    def generate_from_answers(self):
        """根据回答生成产品设计"""
        app_type = self.answers.get('app_type', '')
        main_problem = self.answers.get('main_problem', '')
        target_user = self.answers.get('target_user', '')
        monetization = self.answers.get('monetization', '')

        # 生成App名称
        app_name = self._generate_app_name(main_problem)

        # 生成hook（吸引用户的标语）
        hook = self._generate_hook(main_problem, target_user)

        # 生成关键功能列表
        key_features = self._generate_features(app_type, main_problem)

        # 生成付费原因
        why_pay = self._generate_why_pay(monetization, main_problem)

        # 生成病毒传播机制
        viral = self._generate_viral(self.answers.get('viral_mechanism', ''))

        # 生成留存机制
        retention = self._generate_retention(self.answers.get('retention', ''))

        return {
            "app_name": app_name,
            "original_name": app_name,
            "description": main_problem,
            "hook": hook,
            "app_type": app_type,
            "target_user": target_user,
            "key_features": key_features,
            "why_users_will_pay": why_pay,
            "viral_mechanism": viral,
            "retention": retention,
            "pricing": "$1.99 one-time purchase" if "1.99" in monetization or "一次性" in monetization else monetization,
            "monetization_model": monetization,
            "ui_mockup": "Modern, clean design with clear call-to-action",
            "app_icon": self._generate_icon(key_features),
            "accent_color": self._generate_color(),
            "target_market": "US, UK, CA - Western markets",
            "key_insight": f"Pain point: {main_problem} | Solution: {hook}"
        }

    def _generate_app_name(self, problem):
        """根据问题生成App名称"""
        names = []
        if "voice" in problem.lower() or "变声" in problem:
            names = ["VoiceMorphX", "MorphVoice", "VoiceFX", "SoundMorph"]
        elif "photo" in problem.lower() or "图" in problem:
            names = ["PhotoPro", "SnapMaster", "PicFlow", "VisualFX"]
        elif "video" in problem.lower() or "视频" in problem:
            names = ["VideoLab", "ClipMaster", "ReelFX", "VidMate"]
        elif "music" in problem.lower() or "音乐" in problem:
            names = ["SoundWave", "MusicFX", "BeatLab", "TuneMorph"]
        else:
            names = ["AppX", "ProTool", "QuickApp", "SmartApp"]

        return names[0]

    def _generate_hook(self, problem, target):
        """生成吸引人的hook"""
        hooks = [
            f"Transform your {target.split()[0] if target else 'voice'} instantly!",
            f"Make your {target.split()[0] if target else 'content'} go viral!",
            f"One tap to {problem[:20] if problem else 'amazing results'}!",
            "Perfect for TikTok, Instagram, and social media!",
            "Stand out from the crowd - try it now!"
        ]
        return hooks[0]

    def _generate_features(self, app_type, problem):
        """根据类型生成功能列表"""
        base_features = [
            "One-tap recording and processing",
            "8+ amazing effects/filters",
            "Preview before saving",
            "Direct share to TikTok, Instagram, YouTube",
            "Save to gallery or files"
        ]
        return base_features

    def _generate_why_pay(self, monetization, problem):
        """生成付费原因"""
        return [
            f"No ads, no subscription - pure value",
            "Made for creators who want to stand out",
            "Professional results in seconds",
            "One-time purchase, yours forever"
        ]

    def _generate_viral(self, mechanism):
        """生成病毒传播机制"""
        if not mechanism:
            return "Share your creations - friends ask 'how did you do that?'"
        return mechanism

    def _generate_retention(self, retention):
        """生成留存机制"""
        if not retention:
            return "Template library updates weekly with new trending phrases"
        return retention

    def _generate_icon(self, features):
        """根据功能生成图标建议"""
        icons = ["waveform.and.mic", "camera.filters", "sparkles", "wand.and.stars", "bolt.fill"]
        return icons[0]

    def _generate_color(self):
        """生成主题色"""
        colors = ["#6C5CE7", "#00CEC9", "#E17055", "#FDCB6E", "#74B9FF"]
        return colors[0]


# ==================== 欧美市场适配模块 ====================

class WesternMarketAdapter:
    """
    欧美市场适配 - 确保App符合西方用户习惯
    """

    def __init__(self):
        pass

    def adapt(self, design):
        """对产品设计进行欧美市场适配"""
        adapted = design.copy()

        # 1. 检查App名称是否已被占用
        adapted["name_alternatives"] = self._check_name_conflicts(design["app_name"])

        # 2. 生成英文名称
        adapted["english_name"] = self._generate_english_name(design["app_name"])

        # 3. 适配UI/UX描述
        adapted["ui_guidelines"] = self._generate_ui_guidelines()

        # 4. 生成文化敏感度检查
        adapted["cultural_check"] = self._check_cultural_sensitivity(design)

        # 5. 适配定价心理
        adapted["pricing_psychology"] = self._analyze_pricing_psychology(design.get("pricing", "$1.99"))

        return adapted

    def _check_name_conflicts(self, name):
        """检查名称冲突"""
        # 简化版本，实际应该调用API检查
        conflicts = ["VoiceMorph", "TikTok", "Instagram"]
        alternatives = []

        if name in conflicts:
            alternatives = [f"{name}X", f"{name}Pro", name.replace(" ", "")]

        return alternatives if alternatives else [name]

    def _generate_english_name(self, original_name):
        """生成英文名称"""
        # 如果原名是英文就直接返回
        if original_name.isascii():
            return original_name

        # 否则翻译
        translations = {
            "变声": "VoiceMorph",
            "声音": "Sound",
            "视频": "Video",
            "照片": "Photo",
            "编辑": "Editor"
        }

        for cn, en in translations.items():
            if cn in original_name:
                return original_name.replace(cn, en)

        return f"{original_name}Pro"

    def _generate_ui_guidelines(self):
        """生成UI设计指南"""
        return """
- Clean, minimalist design
- Large touch targets (minimum 44pt)
- Dark mode support
- Haptic feedback on interactions
- Smooth animations (60fps)
- Clear visual hierarchy
- Sans-serif fonts (SF Pro)
- Generous white space
- High contrast text
- Accessible to all users
"""

    def _check_cultural_sensitivity(self, design):
        """文化敏感度检查"""
        return {
            "colors": "Avoid red in Western cultures (can mean danger/error). Purple is associated with royalty/luxury.",
            "numbers": "Avoid number 4 (sounds like 'death' in Chinese). Use 7 (lucky), 8 (prosperity).",
            "symbols": "Avoid Swastika globally. Use stars, hearts, checkmarks.",
            "language": "Use simple English. Avoid idioms that don't translate.",
            "images": "Use diverse, inclusive imagery for Western markets."
        }

    def _analyze_pricing_psychology(self, price):
        """定价心理分析"""
        return {
            "price_point": price,
            "psychology": "$1.99 feels like 'almost free' vs $2.00",
            "positioning": "Premium but accessible",
            "comparison": "Less than a coffee, more valuable than a subscription"
        }


# ==================== App Store 信息生成模块 ====================

class AppStoreGenerator:
    """
    生成App Store所需的所有信息
    """

    def __init__(self):
        pass

    def generate(self, design):
        """生成完整的App Store配置"""

        return {
            "app": {
                "name": design.get("english_name", design["app_name"]),
                "bundle_id": f"com.autoapp.{design['app_name'].lower().replace(' ', '')}",
                "price": 1.99,
                "price_tier": "Tier 2",
                "category": {
                    "primary": "Entertainment",
                    "secondary": "Photo & Video"
                },
                "age_rating": "4+"
            },

            "app_store": {
                "subtitle": self._generate_subtitle(design),
                "promotional_text": self._generate_promo_text(design),
                "description": self._generate_description(design),
                "keywords": self._generate_keywords(design)
            },

            "screenshots": {
                "required_sizes": [
                    {"name": "6.7-inch", "width": 1290, "height": 2796},
                    {"name": "6.5-inch", "width": 1242, "height": 2688}
                ],
                "suggested_content": [
                    "Hero shot with app icon and tagline",
                    "Main feature demonstration",
                    "Key effects/filters showcase",
                    "Template/library preview",
                    "Share/save confirmation screen"
                ]
            },

            "age_rating": {
                "parental_control": False,
                "age_verification": False,
                "unrestricted_web_access": False,
                "user_generated_content": False,
                "messaging": False,
                "advertising": False
            }
        }

    def _generate_subtitle(self, design):
        """生成副标题（30字符内）"""
        return "Transform your voice instantly!"

    def _generate_promo_text(self, design):
        """生成推广文案（170字符内）"""
        return f"Transform your voice instantly! {design.get('english_name', design['app_name'])} lets you record with 8 amazing effects. Perfect for TikTok, pranking friends, and sharing to social media. Download now!"

    def _generate_description(self, design):
        """生成长描述"""
        app_name = design.get('english_name', design['app_name'])
        hook = design.get('hook', '')
        features = design.get('key_features', [])

        desc = f"""**{app_name} - {hook}**

Unleash your creativity with {app_name}, the ultimate voice changing app! Whether you're making TikTok videos, pranking friends, or just having fun, {app_name} has everything you need.

**FEATURES:**
"""
        for feature in features:
            desc += f"- {feature}\n"

        desc += """
**PERFECT FOR:**
- TikTok creators
- Social media content
- Pranking friends & family
- Having fun with voice effects
- Creating unique audio content

Download now and let your voice be heard!
"""
        return desc

    def _generate_keywords(self, design):
        """生成关键词"""
        base_keywords = [
            "voice changer", "voice morph", "sound effects", "voice effects",
            "tiktok", "voice recorder", "audio effects", "sound changer",
            "robot voice", "funny sounds", "voice transformer", "prank app",
            "voice filter", "audio recorder", "social media", "viral content"
        ]

        app_type = design.get('app_type', '').lower()
        if 'voice' in app_type or 'sound' in app_type:
            base_keywords.extend(["voice over", "voice actor", "audio editor"])

        return base_keywords


# ==================== 主程序 ====================

def main():
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║     🎯 iOS Premium App Builder - 无人值守iOS App自动化系统     ║
║                                                              ║
║     从创意到App Store的完整自动化流程                         ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)

    questioner = SocraticQuestioner()
    adapter = WesternMarketAdapter()
    generator = AppStoreGenerator()

    # 如果有命令行参数，使用自动模式
    if len(sys.argv) > 1 and sys.argv[1] == "--auto":
        print("\n🚀 自动模式：使用默认配置生成App...")

        # 使用默认问题生成设计
        design = {
            "app_type": "voice changing",
            "main_problem": "Users want to create fun voice content for TikTok and social media",
            "target_user": "Gen Z (13-25), TikTok creators, pranksters",
            "differentiation": "Realistic voice effects, one-tap recording, viral templates",
            "monetization": "$1.99 one-time purchase",
            "viral_mechanism": "Share voice creations - friends ask 'how did you do that?'",
            "retention": "Template library updates weekly with new trending phrases",
            "app_name": "VoiceMorphX",
            "english_name": "VoiceMorphX",
            "hook": "Transform your voice instantly!",
            "key_features": [
                "8 realistic voice effects (Robot, Monster, Chipmunk, Alien, Echo, Deep, Helium, Normal)",
                "One-tap recording and voice changing",
                "Preview before sharing",
                "Direct share to TikTok, WhatsApp, Snapchat",
                "Save to gallery or files"
            ],
            "why_users_will_pay": [
                "Made for TikTok creators - videos that get noticed",
                "No ads, no subscription, just pure fun",
                "Realistic voice effects that sound amazing",
                "One-tap share to TikTok, WhatsApp, Snapchat"
            ],
            "pricing": "$1.99 one-time purchase",
            "app_icon": "waveform.and.mic",
            "accent_color": "#6C5CE7"
        }

    else:
        # 交互式问答
        questioner.ask_phase1()
        questioner.ask_phase2()
        design = questioner.generate_from_answers()

    # 欧美市场适配
    print("\n🌍 正在进行欧美市场适配...")
    adapted_design = adapter.adapt(design)

    # 生成App Store信息
    print("📱 正在生成App Store配置...")
    appstore_config = generator.generate(adapted_design)

    # 保存结果
    output_dir = "/Users/bytedance/Documents/vsCode/ios_app_builder/output"
    os.makedirs(output_dir, exist_ok=True)

    # 保存产品设计
    with open(f"{output_dir}/app_design.json", "w") as f:
        json.dump(adapted_design, f, indent=2, ensure_ascii=False)

    # 保存App Store配置
    with open(f"{output_dir}/appstore_config.json", "w") as f:
        json.dump(appstore_config, f, indent=2, ensure_ascii=False)

    # 生成Markdown报告
    generate_markdown_report(adapted_design, appstore_config, output_dir)

    print("\n" + "="*60)
    print("✅ 生成完成！")
    print("="*60)
    print(f"\n📁 输出目录: {output_dir}")
    print(f"   - app_design.json (产品设计)")
    print(f"   - appstore_config.json (App Store配置)")
    print(f"   - AppStore_Content.md (完整文案报告)")
    print("\n🚀 下一步:")
    print("   1. 查看输出文件")
    print("   2. 运行 western_199_build.sh 构建App")
    print("   3. 在App Store Connect填写信息")


def generate_markdown_report(design, appstore_config, output_dir):
    """生成Markdown格式的报告"""

    app_name = appstore_config["app"]["name"]
    app_store = appstore_config["app_store"]

    md = f"""# {app_name} - App Store 完整内容

## 📱 App 信息

| 项目 | 内容 |
|------|------|
| App名称 | {app_name} |
| Bundle ID | {appstore_config['app']['bundle_id']} |
| 定价 | ${appstore_config['app']['price']} |
| 分类 | {appstore_config['app']['category']['primary']} / {appstore_config['app']['category']['secondary']} |
| 年龄分级 | {appstore_config['app']['age_rating']} |

---

## 🏷️ 副标题（30字符内）

{app_store['subtitle']}

---

## 📝 推广文案（170字符内）

{app_store['promotional_text']}

---

## 📄 应用描述

{app_store['description']}

---

## 🔑 关键词

{', '.join(app_store['keywords'])}

---

## 📸 截图尺寸要求

| 设备 | 尺寸 |
|------|------|
| 6.7\" Display | 1290 × 2796 px |
| 6.5\" Display | 1242 × 2688 px |

---

## 🎨 设计指南

### 主题色
{design.get('accent_color', '#6C5CE7')}

### 图标
{design.get('app_icon', 'waveform.and.mic')}

### UI原则
- Clean, minimalist design
- Large touch targets (minimum 44pt)
- Dark mode support
- Haptic feedback on interactions
- Smooth animations (60fps)

---

## 📋 部署检查清单

- [ ] 确认App名称未被占用
- [ ] 上传截图（6.7\" 和 6.5\"）
- [ ] 填写所有App Store元数据
- [ ] 设置价格（$1.99）
- [ ] Archive并上传构建
- [ ] 提交审核

---

*生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""

    with open(f"{output_dir}/AppStore_Content.md", "w") as f:
        f.write(md)


if __name__ == "__main__":
    main()
