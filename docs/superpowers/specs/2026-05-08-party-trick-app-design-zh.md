# Party Trick - Reaction Recorder
## 设计说明书
### 日期: 2026-05-08

## 概述
- **App名称**: `Party Trick - Reaction Recorder`
- **定价**: $0.99 一次性付费
- **核心吸引力**: 录制朋友对有趣音效的反应并分享
- **核心原则**: 在App Store上包装成"派对音效工具"，但真实价值在于恶作剧反应录制

---

## 1. 产品策略

### 定位
- **品牌**: 有趣、好玩、派对氛围
- **目标用户**: 16-30岁，喜欢整蛊朋友并在社交媒体分享
- **价值主张**: 40+高品质音效 + 一键录制 + 轻松分享 = $0.99的价值
- **App Store关键词**: `party sounds`, `reaction recorder`, `sound effects`, `video share`, `custom sounds`
- **禁用关键词**: `prank`, `scare`, `trick` (恶作剧、吓人、整蛊)

### 营销截图
1. 主音效界面（明亮友好的UI）
2. 录制模式进行中
3. 预览界面及分享选项
4-5. 社交分享示例

---

## 2. 功能集

### 核心功能
- ✅ 40-45个高品质内置音效（WAV格式）
- ✅ 轻触播放音效（不录制）
- ✅ 长按开始3秒倒计时 → 播放音效 → 继续录制
- ✅ 手动停止录制按钮
- ✅ 录制预览和导出选项
- ✅ Quick Deck（收藏夹）
- ✅ 自定义音效导入（文件/iCloud/新录音）
- ✅ 社交分享（TikTok/Instagram/消息）

### 导出选项
- 📹 纯视频
- 🔊 视频+音效（合成在一起）
- 🖼️ 动态GIF

### 音效分类
| 分类 | 描述 | 数量 |
|------|------|------|
| 🎉 Party Starter(派对开场) | 人群欢呼、派对喇叭、起哄 | 8 |
| 😂 Funny Reactions(搞笑) | 打嗝、笑声、傻声音 | 9 |
| 😱 Surprise(惊喜) | 突然的声音、戏剧性音效 | 8 |
| 🤔 Awkward(尴尬) | 囧境、沉默、紧张的声音 | 7 |
| 🎬 Movie FX(电影特效) | 经典电影音效 | 8 |

### 延后功能
- ❌ 音效编辑
- ❌ iCloud同步
- ❌ 录制历史
- ❌ 应用内购

---

## 3. 用户流程

### 主要流程（长按录制）
```
1. 用户浏览音效分类
2. 用户找到想用的音效
3. **长按音效按钮**
4. 开始3秒倒计时（UI设计得隐蔽）
5. 音效自动播放
6. 继续录制
7. 用户点击**停止**按钮
8. 出现预览屏幕
9. 用户选择导出格式
10. 用户分享到社交媒体
```

### 次要流程（仅播放）
```
1. 用户轻触音效按钮
2. 音效播放（不录制）
3. 可选择添加到Quick Deck
```

---

## 4. 视觉设计

### 双UI模式
- **主UI**: 明亮、好玩的派对主题
  - 颜色: 橙色、紫色、青色点缀
  - 友好、干净的美学
  - 看起来像正常的音效app

- **录制模式UI**: 更暗的"专业"外观
  - 配色切换成暗色主题
  - 显眼的红色停止按钮
  - 极简装饰（无其他干扰）

### 录制指示器
- 状态栏有一个小小的、不显眼的红色指示器
- 不完全隐藏（为了App Store合规）
- 但又不会明显到破坏恶作剧效果

---

## 5. 技术架构

### 文件结构（规划）
```
PrankMaster/
├── PrankMasterApp.swift
├── Models/
│   ├── Sound.swift
│   ├── SoundCategory.swift
│   └── ExportOptions.swift
├── Views/
│   ├── ContentView.swift
│   ├── SoundboardView.swift
│   ├── SoundButton.swift
│   ├── RecordingView.swift
│   ├── PreviewExportView.swift
│   └── QuickDeckSection.swift
├── Services/
│   ├── AudioPlayer.swift
│   ├── Recorder.swift
│   └── Exporter.swift
└── Resources/
    └── Sounds/ (WAV文件)
```

### 核心组件
- **AudioPlayer**: 使用AVAudioPlayer播放音效
- **Recorder**: AVCaptureSession + AVCaptureMovieFileOutput
- **Exporter**: AVAssetExportSession + AVComposition 合成音效
- **数据持久化**: UserDefaults保存Quick Deck收藏

---

## 6. 成功标准

### App Store
- 无拒绝地通过审核
- 良好评分（4.3+星）

### 产品市场匹配
- 下载: 首月1000+
- 评论中提到录制/分享是核心价值
- 用户用它创作内容

### 技术质量
- 无崩溃
- 录制工作可靠
- 导出成功完成
- App大小 < 50MB

---

## 7. 注意事项

### App Store合规策略
- 所有录制对拿着手机的人都是明显可见的
- 状态栏指示器对使用app的人可见
- app文案从不提到"恶作剧"或"吓到人"
- 所有营销都强调"派对游戏"和"录制笑声"

### 自定义音效导入
- 文件类型: WAV、MP3、M4A
- 来源: 文件app、iCloud Drive
- 也允许在app内录制新音效
