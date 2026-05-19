#!/usr/bin/env python3
"""
欧美市场 $1.99 一次性付费App创意生成器
不是功能列表，而是让用户掏钱的完整方案
$1.99 一次性付费特点：
- 简单实用工具
- 解决特定痛点
- 简洁UI
- 无订阅
"""
import json
import random
import sys


# 欧美市场 $1.99 一次性付费App创意
WESTERN_199_APPS = {
    "ScreenMirror": {
        "name": "ScreenMirror",
        "description": "Quick phone-to-computer screen mirroring for presentations",
        "hook": "Show your phone screen on any computer in 3 seconds - no cables, no setup",
        "why_users_will_pay": [
            "Business professionals need this every week for presentations",
            "Much cheaper than paid alternatives ($19.99)",
            "No subscription - pay once, own forever",
            "Works with any computer via QR code"
        ],
        "key_features": [
            "QR code instant connection",
            "High quality mirroring",
            "Auto rotates with device",
            "No Wi-Fi required - hotspot works",
            "Touch support from computer"
        ],
        "pricing": "$1.99 one-time purchase",
        "viral_mechanism": "Demo it in meetings - everyone asks \"what app is that?\"",
        "retention": "People need this for every client presentation",
        "ui_mockup": "Clean, minimal UI - big QR code in center, status at bottom",
        "monetization_model": "One-time purchase only - no IAP",
        "target_market": "US, UK, EU - business professionals, teachers, trainers",
        "app_icon": "laptopcomputer.and.iphone",
        "accent_color": "#007AFF"
    },

    "QuickNote": {
        "name": "QuickNote",
        "description": "Instant note taking from lock screen",
        "hook": "Type notes before you unlock your phone - 2 seconds faster than any other app",
        "why_users_will_pay": [
            "Everyone has had \"I'll remember that\" moments - then forgot",
            "Widget on lock screen - no opening apps",
            "Auto saves everything",
            "No subscription for basic functionality"
        ],
        "key_features": [
            "Lock screen widget for instant typing",
            "Auto-save with timestamp",
            "Quick search across all notes",
            "One-tap sharing to any app",
            "Voice dictation"
        ],
        "pricing": "$1.99 one-time purchase",
        "viral_mechanism": "People see you using it and ask how you type so fast",
        "retention": "Used multiple times per day by many users",
        "ui_mockup": "Minimal keyboard-first UI - large text input, quick access tools",
        "monetization_model": "One-time purchase - no ads, no IAP",
        "target_market": "US, Canada, AU - students, busy professionals, parents",
        "app_icon": "note.text.badge.plus",
        "accent_color": "#FF9500"
    },

    "SoundCheck": {
        "name": "SoundCheck",
        "description": "Quick room acoustics test for video calls",
        "hook": "Test how your room sounds before important calls - in 10 seconds",
        "why_users_will_pay": [
            "Remote workers need this daily before Zoom calls",
            "Embarrassment avoidance is worth $1.99",
            "Shows echo, background noise, mic quality",
            "One-time, no subscription"
        ],
        "key_features": [
            "Quick 10-second test",
            "Echo detection",
            "Background noise analysis",
            "Mic quality score",
            "Quick fixes recommendations"
        ],
        "pricing": "$1.99 one-time purchase",
        "viral_mechanism": "Show your score to teammates - they'll want to check theirs",
        "retention": "Used before every important call",
        "ui_mockup": "Clean card-based UI - big score display, simple charts",
        "monetization_model": "One-time purchase - no subscriptions",
        "target_market": "US, UK, EU - remote workers, freelancers, online teachers",
        "app_icon": "waveform.path.ecg",
        "accent_color": "#34C759"
    },

    "PocketMeasure": {
        "name": "PocketMeasure",
        "description": "AR measurement tool that's actually easy to use",
        "hook": "Measure anything with your camera - no manual aiming required",
        "why_users_will_pay": [
            "Other AR measure apps are too complicated",
            "DIY/home improvement is huge in Western markets",
            "Save trips to store for measuring tape",
            "One-time, no subscription"
        ],
        "key_features": [
            "Auto-detects edges and corners",
            "One-tap measurement",
            "Save measurements with photos",
            "Imperial and metric units",
            "Area and volume calculations"
        ],
        "pricing": "$1.99 one-time purchase",
        "viral_mechanism": "People see you using it in stores - asks \"how?\"",
        "retention": "Every time you buy furniture or do home projects",
        "ui_mockup": "Clean camera view with AR overlay - big measurements, simple controls",
        "monetization_model": "One-time purchase - no ads, no IAP",
        "target_market": "US, CA, AU - homeowners, DIY enthusiasts, shoppers",
        "app_icon": "ruler",
        "accent_color": "#5856D6"
    },

    "FocusTimer": {
        "name": "FocusTimer",
        "description": "Beautiful minimal Pomodoro timer that stays out of your way",
        "hook": "The Pomodoro timer that actually helps you focus - no distractions",
        "why_users_will_pay": [
            "Free timers have ads, subscriptions, or too many features",
            "Students and remote workers pay for focus",
            "Clean, minimal design",
            "One-time purchase, forever updates"
        ],
        "key_features": [
            "Beautiful minimal timer display",
            "Custom work/break intervals",
            "Session history and stats",
            "Haptic feedback",
            "Beautiful watch companion app"
        ],
        "pricing": "$1.99 one-time purchase",
        "viral_mechanism": "People see your screen - asks \"what timer is that?\"",
        "retention": "Daily use for students and knowledge workers",
        "ui_mockup": "Minimal full-screen timer - just the time, no clutter",
        "monetization_model": "One-time purchase - no ads, no subscriptions",
        "target_market": "US, UK, EU - students, developers, writers",
        "app_icon": "timer",
        "accent_color": "#FF3B30"
    },

    "ColorSnap": {
        "name": "ColorSnap",
        "description": "Instant color palette creator from photos",
        "hook": "Point your camera at anything - get perfect color palettes in 1 second",
        "why_users_will_pay": [
            "Designers, artists, students need this regularly",
            "Perfect color matching every time",
            "Professional features at $1.99 price",
            "One-time, no subscription model"
        ],
        "key_features": [
            "Point camera at anything - instant palette",
            "HEX, RGB, HSL values",
            "Save and organize palettes",
            "Export to design tools",
            "Color harmony suggestions"
        ],
        "pricing": "$1.99 one-time purchase",
        "viral_mechanism": "Designers show their palettes to other designers",
        "retention": "Every design project needs color inspiration",
        "ui_mockup": "Clean camera view with color cards, easy swiping, export options",
        "monetization_model": "One-time purchase only",
        "target_market": "US, UK, EU - designers, artists, students, architects",
        "app_icon": "eyedropper.halffull",
        "accent_color": "#AF52DE"
    },

    "SoundBoardFX": {
        "name": "SoundBoardFX",
        "description": "One-tap sound effects board for parties and pranks",
        "hook": "Become the life of the party - 50+ hilarious sounds at your fingertips",
        "why_users_will_pay": [
            "Free sound boards are cluttered with ads",
            "Perfect for parties, group chats, pranks",
            "Unique premium sounds you won't find elsewhere",
            "One-time purchase, no subscription"
        ],
        "key_features": [
            "50+ curated premium sounds",
            "4x4 sound pad grid - tap to play",
            "Sound categories (Fart, Airhorn, Laugh, Movie, etc.)",
            "Fun visual feedback when sounds play",
            "Volume control and sound customization"
        ],
        "pricing": "$1.99 one-time purchase",
        "viral_mechanism": "Play sounds in group chats - everyone asks for the app",
        "retention": "Every party, gathering, or prank session",
        "ui_mockup": "Colorful 4x4 grid with big buttons, category tabs at top, fun animations",
        "monetization_model": "One-time purchase - no ads, no IAP",
        "target_market": "US, UK, CA - party people, group chat users, pranksters",
        "app_icon": "speaker.wave.3.fill",
        "accent_color": "#FF2D55"
    },

    "VoiceMorph": {
        "name": "VoiceMorph",
        "description": "Voice changing tool for TikTok creators and pranksters",
        "hook": "Make TikTok videos that go viral - robot, monster, alien voices in one tap",
        "why_users_will_pay": [
            "Made for TikTok creators - videos that get noticed",
            "No ads, no subscription, just pure fun",
            "Realistic voice effects that sound amazing",
            "One-tap share to TikTok, WhatsApp, Snapchat"
        ],
        "key_features": [
            "8 realistic voice effects (Robot, Monster, Chipmunk, Alien, Echo, Deep, Helium, Normal)",
            "One-tap recording and voice changing",
            "Preview before sharing",
            "Direct share to TikTok, WhatsApp, Snapchat",
            "Save to gallery or files"
        ],
        "pricing": "$1.99 one-time purchase",
        "viral_mechanism": "Share your voice creations - friends ask 'how did you do that?'",
        "retention": "Template library updates weekly with new trending phrases",
        "ui_mockup": "Dark theme with big record button, sound effect grid, easy share buttons",
        "monetization_model": "One-time purchase - no ads, no IAP",
        "target_market": "US, UK, CA - Gen Z (13-25), TikTok creators, pranksters",
        "app_icon": "waveform.and.mic",
        "accent_color": "#6C5CE7"
    }
}


def generate_western_199_app():
    """Generate a $1.99 Western market app"""

    # 只选择 VoiceMorph 进行技术验证
    selected = WESTERN_199_APPS["VoiceMorph"]

    # Add random suffix
    suffix = random.randint(1000, 9999)
    app_name = selected["name"] + str(suffix)

    return {
        "app_name": app_name,
        "original_name": selected["name"],
        "description": selected["description"],
        "hook": selected["hook"],
        "why_users_will_pay": selected["why_users_will_pay"],
        "key_features": selected["key_features"],
        "pricing": selected["pricing"],
        "viral_mechanism": selected["viral_mechanism"],
        "retention": selected["retention"],
        "ui_mockup": selected["ui_mockup"],
        "monetization_model": selected["monetization_model"],
        "target_market": selected["target_market"],
        "app_icon": selected["app_icon"],
        "accent_color": selected["accent_color"],
        "key_insight": f"Pain point: {selected['description']} | Solution: {selected['hook']}"
    }


def main():
    idea = generate_western_199_app()

    # Only output JSON for script usage
    print(json.dumps(idea, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    sys.exit(main())
