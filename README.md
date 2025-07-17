
[🇨🇳 中文 | 🇺🇸 English](README.md | README_EN.md)

# 🌙 午夜回响 Midnight Echo

> 情感树洞与疗愈路径生成器
> Emotional Vault & Healing Pathway Generator

一个基于Python和Streamlit的情感支持应用，为用户提供私密的情感表达空间和个性化的疗愈建议。

## ✨ 核心功能

### 🌸 情感树洞与记忆封存 (Emotional Vault & Memory Archive)

- **私密日记空间**: 创建绝对私密的数字树洞，安全记录内心想法
- **智能情感分析**: 使用NLP技术分析文本中的核心情绪和情感强度
- **仪式感交互**: 提供记忆"封存"、"放飞"、"粉碎"等象征性释放方式
- **视觉化效果**: 丰富的动画效果增强情感表达的仪式感

### 🌟 个性化疗愈路径生成器 (Personalized Healing Pathway)

- **智能疗愈建议**: 根据情感分析自动生成个性化疗愈方案
- **音乐疗法**: 推荐适合当前情绪的音乐，支持多平台链接
- **正念冥想**: 提供针对性的冥想指导和呼吸练习
- **积极干预**: 展示励志语句和建议活动，引导注意力转移

## 🛠️ 技术栈

- **后端框架**: Python 3.12+
- **用户界面**: Streamlit
- **包管理**: uv
- **情感分析**: NLTK + TextBlob
- **数据处理**: Pandas + NumPy
- **可视化**: Plotly
- **存储**: JSON文件存储

## 🚀 快速开始

### 环境要求

- Python 3.12 或更高版本
- uv 包管理器

### 安装步骤

1. **克隆项目**
```bash
git clone https://github.com/zym9863/Midnight-Echo.git
cd "Midnight Echo"
```

2. **创建虚拟环境**
```bash
uv venv
```

3. **激活虚拟环境**
```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

4. **安装依赖**
```bash
uv pip install -e .
```

5. **启动应用**
```bash
streamlit run app.py
```

6. **访问应用**
打开浏览器访问 `http://localhost:8501`

## 📖 使用指南

### 🌸 情感树洞

1. 在文本框中写下你的真实感受
2. 点击"🔮 分析情感"按钮
3. 查看情感分析结果和可视化
4. 选择记忆处理方式：
   - 📦 **封存记忆**: 安全保存，暂时忘却
   - 🎈 **放飞记忆**: 象征性释放负面情绪
   - 💾 **保存记忆**: 保留以备日后回顾
   - 🗑️ **粉碎记忆**: 彻底删除不想保留的记忆

### 🌟 疗愈路径

1. 输入当前感受或选择快速情感模板
2. 获取个性化疗愈建议：
   - 🎵 **音乐推荐**: 适合当前情绪的音乐
   - 🧘 **正念冥想**: 引导性冥想练习
   - 💫 **励志语句**: 鼓舞人心的话语
   - 🎯 **建议活动**: 具体可执行的疗愈行动

### 📊 情感统计

- 查看情感分布饼图
- 分析记忆处理方式
- 获取疗愈洞察和建议

### 🔍 记忆搜索

- 通过关键词搜索历史记忆
- 按情感类型筛选
- 回顾个人情感历程

## 🎵 音乐推荐系统

应用内置丰富的音乐数据库，包含：

- **古典音乐**: 贝多芬、德彪西、萨蒂等大师作品
- **现代古典**: Max Richter、Ludovico Einaudi等
- **自然音效**: 雨声、海浪、森林等自然声音
- **氛围音乐**: 专为放松和冥想设计的音乐
- **民族音乐**: 二胡、古筝等中国传统乐器

支持跳转到以下平台：
- 🔴 YouTube
- 🟢 Spotify
- 🍎 Apple Music
- 🎵 网易云音乐

## 🎨 视觉效果

- **情感可视化**: 动态展示情感强度和类型
- **记忆处理动画**: 封存、放飞、粉碎等特效
- **疗愈进度条**: 可视化疗愈过程
- **粒子效果**: 增强交互体验的视觉反馈

## 📁 项目结构

```
Midnight Echo/
├── midnight_echo/              # 核心模块
│   ├── __init__.py
│   ├── emotion_analyzer.py     # 情感分析
│   ├── memory_vault.py         # 记忆存储
│   ├── healing_generator.py    # 疗愈路径生成
│   ├── music_recommender.py    # 音乐推荐
│   └── visual_effects.py       # 视觉效果
├── data/                       # 数据存储目录
│   └── memories.json          # 记忆数据文件
├── app.py                      # Streamlit主应用
├── pyproject.toml             # 项目配置
├── README.md                  # 项目文档
└── test_*.py                  # 测试文件
```

## 🧪 测试

运行完整测试套件：

```bash
python test_complete_app.py
```

单独测试各模块：

```bash
python test_emotion.py      # 测试情感分析
python test_memory.py       # 测试记忆存储
python test_healing.py      # 测试疗愈生成
```

## 🔒 隐私保护

- **本地存储**: 所有数据存储在本地，不上传到任何服务器
- **完全私密**: 记忆内容只有用户本人可以访问
- **可控删除**: 用户可以随时删除任何记忆数据
- **无追踪**: 不收集任何用户行为数据

## 🤝 贡献指南

欢迎贡献代码、报告问题或提出建议！

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🙏 致谢

- **NLTK**: 自然语言处理工具包
- **Streamlit**: 快速构建数据应用的框架
- **TextBlob**: 简单的文本处理库
- **Plotly**: 交互式可视化库

---

> 💝 "在最深的黑夜里，我们都需要一束光。午夜回响，愿成为你心中的那束光。"

*Midnight Echo - 让每一个深夜的回响，都成为治愈的开始。*