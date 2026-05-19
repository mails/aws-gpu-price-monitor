# PrankMaster v2 - 产品设计文档

> 版本: 2.0
> 日期: 2026-04-30
> 状态: Revised for Western $1.99 launch

---

## 产品概览

| 项目 | 内容 |
|------|------|
| App 名称 | PrankMaster |
| Bundle ID | com.autoapp.prankmaster |
| 类型 | Entertainment |
| 目标市场 | US, UK, CA, AU |
| 目标用户 | 18-34 岁，party host、短视频段子创作者、group chat 活跃用户 |
| 定价 | $1.99 一次性买断 |
| 最低 iOS 版本 | iOS 15.0+ |

---

## 核心方向

### 主标语
**Hit Play. Capture The Reaction.**

### 一句话定位
PrankMaster 不再是“假电话 + 假短信 + 音效板”的大杂烩，而是一个更容易过审、也更像欧美付费产品的 **party soundboard + comedy clip studio**。

### 为什么要改
- 旧方案过度依赖 fake call / fake text 叙事，审核风险高
- 功能太散，$1.99 的付费理由反而不清楚
- “TikTok 直连分享 + 每周更新 + 邀请奖励”对单次买断 App 来说维护成本过高

---

## Launch Scope

### 1. Reaction Soundboard
- 60-80 个精选音效，不追求数量堆砌
- 分类: Funny, Party, Jump, Reaction, Chaos
- 支持 favorites、recently used、quick deck
- 支持 haptics 和 instant replay

### 2. Scene Studio
- 生成明确虚构的 chat-style joke cards
- 使用自有风格化 UI，不复制 iMessage 或系统短信界面
- 提供 caption、avatar、timestamp、theme 模板
- 导出静态图，适合 meme、skit、group chat

### 3. Reaction Recorder
- 3 秒倒计时后触发音效并开始录制
- 支持 front camera reaction clip
- 支持 9:16 vertical export
- 支持保存到 Photos 和系统分享

### 4. Export & Share
- 使用 iOS share sheet，而不是承诺“平台直连”
- 默认导出视频或图片到本地
- 分享目标聚焦 TikTok, Instagram, WhatsApp, Snapchat

---

## 明确删减

以下内容不进入 V1:
- 假电话
- 模拟真实 iOS 来电界面
- 模拟真实短信 UI
- 邀请奖励
- 成就系统
- 每周固定更新承诺
- 强绑定 TikTok hashtag 或 viral 口号

---

## 风险控制

### 审核口径
- 不发送真实电话或真实短信
- 不伪装成系统通信能力
- 不在截图和文案里暗示“可骗过别人”或“可真实冒充联系人”

### 文案口径
- 强调 funny sounds、reaction clips、fictional scenes
- 避免 ultimate prank app、go viral instantly、fake caller 这类高风险或低信任表达

### 年龄分级建议
- 先按 9+ 作为内部目标准备素材
- 最终以 App Store Connect questionnaire 结果为准

---

## 为什么用户愿意付 $1.99

- 立即可用: 打开就能放音效、录反应、导图片
- 无广告、无订阅、无登录，购买决策简单
- 比多个免费工具拼装更快，适合 party 和短内容创作
- 精选体验比“100 个功能但都一般”更容易被感知到价值

## UI 与品牌建议

- 色彩从旧版紫色切换到更有冲击力的 orange-red 主色，降低“廉价 prank toy”感
- 首页默认展示 quick deck，不做复杂 tab 迷宫
- 首屏先让用户 3 秒内点到第一个 sound，不先讲故事
- 录制和导出按钮始终保持同一位置，减少试错

---

## App Store 策略

### 副标题建议
**Soundboard & Comedy Clips**

### 截图顺序
1. Hero: Instant laughs for parties and skits
2. Soundboard: quick deck + favorites
3. Scene Studio: fictional joke card templates
4. Recorder: countdown + reaction capture
5. Export: vertical clip ready to share

### Custom Product Pages
建议至少准备 3 组落地页角度:
- Party sounds
- Reaction clips
- Fictional scene cards

---

## 开发里程碑

| 阶段 | 内容 | 时间 |
|------|------|------|
| Phase 1 | Soundboard + favorites + quick deck | Week 1 |
| Phase 2 | Recorder + export + share sheet | Week 2 |
| Phase 3 | Scene Studio + templates | Week 3 |
| Phase 4 | Polish + localization + TestFlight | Week 4 |

---

## Launch 检查清单

- [ ] 不再出现 fake caller / fake SMS 的核心叙事
- [ ] Scene Studio 使用自有视觉风格，不模仿系统 UI
- [ ] Promotional text 和 screenshot 口径一致
- [ ] 关键词控制在 100 字符以内
- [ ] 年龄分级按 App Store Connect questionnaire 最终确认
- [ ] 截图突出 instant value，不堆功能列表

---

## 结论

这个版本的 PrankMaster 更像一个真正可卖的 Western $1.99 App: 范围更小，审核口径更稳，付费理由更直接，维护承诺也更现实。

