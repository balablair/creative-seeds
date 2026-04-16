# creative-seeds

一个帮你产创意种子的 Claude skill。

种子不是成品文案——是一个核心意象加一句话，拿走之后可以长成图文、海报、视频脚本、一条朋友圈。

不只是营销。科普传播、教育表达、公益沟通、讲故事——任何"让人看进去"的传播任务都能用。

---

## 核心方法：双子树同构点

大多数创意工具让你"头脑风暴"。这个 skill 让你找**同构点**——产品深层语义和受众深层感受真正撞上的地方。

| 产品树（便利店三明治） | 受众树（打工人） | 同构点 |
|---|---|---|
| 夹 → 缝隙里的存在 | 会议夹缝 → 夹着活着 | "都被夹着" |
| 现做 → 此刻才有的 | 时间不属于自己 → 活着的感觉是奢侈 | "唯一不被预制的时刻" |

找到同构点，才知道为什么这个创意有力量，不只是"感觉不错"。

---

## 工作流

```
确认主题 + 受众
    ↓
建双子树（产品树 × 受众生活树）
    ↓
找同构点（甜区：有意外但可追溯）
    ↓
发散 10-20 个方向（SCAMPER / 逆向 / 格式嫁接 / 梗文化）
    ↓
选 1-2 个方向，跑变体
    ↓
提炼种子（核心意象 + 一句话）
    ↓
（可选）种子视觉化 → 生图 prompt → 海报
```

---

## 文件结构

```
creative-seeds/
├── SKILL.md                          # 主 skill 文件
├── references/
│   ├── creative-semantic-tree.md     # 双子树方法论详解
│   ├── creative-poster-methodology.md # 视觉化手法（Phillips & McQuarrie 框架）
│   ├── industry-cases.md             # 10 个品类的套路 + 案例库
│   └── personality-hooks.md          # 人格钩子：口癖 / 立场 / 场景代入
└── scripts/
    ├── generate-poster.py            # 种子 → 海报生图脚本
    └── .env.example                  # API 配置模板
```

---

## 安装

把 `creative-seeds` 文件夹放进你的 skills 目录：

```bash
# Claude Code
~/.claude/skills/creative-seeds/

# Codex
~/.agents/skills/creative-seeds/
```

---

## 生图脚本（可选）

`generate-poster.py` 把种子直接转成海报图片，支持 6 种视觉化手法。

**配置：**

```bash
cp scripts/.env.example scripts/.env
# 编辑 .env，填入 IMAGE_API_URL 和 IMAGE_API_KEY
```

支持所有 OpenAI 兼容格式的生图 API（gpt-image-1、DALL-E 3 等）。

**用法：**

```bash
# 先 dry-run 确认 prompt
python scripts/generate-poster.py \
  --seed "10:47，你今天唯一不用收到的时刻" \
  --technique replacement \
  --subject-a "an office worker" \
  --subject-b "two giant slices of bread with meeting schedules printed on them" \
  --relationship "person sandwiched between meetings like filling in a sandwich" \
  --dry-run

# 确认后生图
python scripts/generate-poster.py \
  --seed "10:47，你今天唯一不用收到的时刻" \
  --technique replacement \
  --subject-a "an office worker" \
  --subject-b "two giant slices of bread with meeting schedules printed on them" \
  --relationship "person sandwiched between meetings like filling in a sandwich" \
  --output ~/Desktop/poster.png
```

可选手法：`replacement` / `fusion` / `scale` / `displacement` / `negative_space` / `visual_pun`

---

## 示例种子

**情绪共鸣型**
> 10:47，你今天唯一不用"收到"的时刻

变体可能：考研党 8:23、新手妈妈 4:17、骑手 12:07——同一结构，换受众就长。

**反差型**
> 我不绿。

三个字留了缝，好奇在缝里。"绿色蔬菜坐教室萝卜翻墙"画太满，反而没力量。

**科普型**
> 你的肠子在蹦床

让小孩理解身体——创意传播不只是卖产品。
