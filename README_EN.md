[🇨🇳 中文 | 🇺🇸 English](README.md | README_EN.md)

# 🌙 Midnight Echo

> Emotional Vault & Healing Pathway Generator

A Python and Streamlit-based emotional support app that provides users with a private space for emotional expression and personalized healing advice.

## ✨ Core Features

### 🌸 Emotional Vault & Memory Archive

- **Private Diary Space**: Create a completely private digital vault to securely record inner thoughts
- **Intelligent Emotion Analysis**: Use NLP techniques to analyze core emotions and emotional intensity in text
- **Ritualistic Interactions**: Offer symbolic release methods such as "archive," "release," and "shatter" for memories
- **Visual Effects**: Rich animations enhance the ritual of emotional expression

### 🌟 Personalized Healing Pathway

- **Smart Healing Suggestions**: Automatically generate personalized healing plans based on emotion analysis
- **Music Therapy**: Recommend music suitable for the current mood, supporting multi-platform links
- **Mindfulness Meditation**: Provide targeted meditation guidance and breathing exercises
- **Positive Interventions**: Display inspirational quotes and suggested activities to redirect attention

## 🛠️ Tech Stack

- **Backend Framework**: Python 3.12+
- **User Interface**: Streamlit
- **Package Management**: uv
- **Emotion Analysis**: NLTK + TextBlob
- **Data Processing**: Pandas + NumPy
- **Visualization**: Plotly
- **Storage**: JSON file storage

## 🚀 Quick Start

### Requirements

- Python 3.12 or higher
- uv package manager

### Installation Steps

1. **Clone the project**
```bash
git clone https://github.com/zym9863/Midnight-Echo.git
cd "Midnight Echo"
```

2. **Create a virtual environment**
```bash
uv venv
```

3. **Activate the virtual environment**
```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

4. **Install dependencies**
```bash
uv pip install -e .
```

5. **Start the app**
```bash
streamlit run app.py
```

6. **Access the app**
Open your browser and visit `http://localhost:8501`

## 📖 User Guide

### 🌸 Emotional Vault

1. Write your true feelings in the text box
2. Click the "🔮 Analyze Emotion" button
3. View the emotion analysis results and visualization
4. Choose a memory processing method:
   - 📦 **Archive Memory**: Safely save and temporarily forget
   - 🎈 **Release Memory**: Symbolically release negative emotions
   - 💾 **Save Memory**: Keep for future review
   - 🗑️ **Shatter Memory**: Permanently delete unwanted memories

### 🌟 Healing Pathway

1. Enter your current feelings or select a quick emotion template
2. Get personalized healing suggestions:
   - 🎵 **Music Recommendation**: Music suitable for your current mood
   - 🧘 **Mindfulness Meditation**: Guided meditation exercises
   - 💫 **Inspirational Quotes**: Uplifting words
   - 🎯 **Suggested Activities**: Concrete healing actions

### 📊 Emotion Statistics

- View emotion distribution pie chart
- Analyze memory processing methods
- Get healing insights and suggestions

### 🔍 Memory Search

- Search historical memories by keyword
- Filter by emotion type
- Review personal emotional history

## 🎵 Music Recommendation System

The app includes a rich music database, featuring:

- **Classical Music**: Works by Beethoven, Debussy, Satie, and more
- **Modern Classical**: Max Richter, Ludovico Einaudi, etc.
- **Nature Sounds**: Rain, ocean waves, forest, and other natural sounds
- **Ambient Music**: Designed for relaxation and meditation
- **Ethnic Music**: Traditional Chinese instruments like erhu, guzheng, etc.

Supports links to the following platforms:
- 🔴 YouTube
- 🟢 Spotify
- 🍎 Apple Music
- 🎵 NetEase Cloud Music

## 🎨 Visual Effects

- **Emotion Visualization**: Dynamically display emotion intensity and type
- **Memory Processing Animations**: Archive, release, shatter, and other effects
- **Healing Progress Bar**: Visualize the healing process
- **Particle Effects**: Enhance interactive experience with visual feedback

## 📁 Project Structure

```
Midnight Echo/
├── midnight_echo/              # Core modules
│   ├── __init__.py
│   ├── emotion_analyzer.py     # Emotion analysis
│   ├── memory_vault.py         # Memory storage
│   ├── healing_generator.py    # Healing pathway generation
│   ├── music_recommender.py    # Music recommendation
│   └── visual_effects.py       # Visual effects
├── data/                       # Data storage directory
│   └── memories.json           # Memory data file
├── app.py                      # Streamlit main app
├── pyproject.toml              # Project config
├── README.md                   # Project documentation
└── test_*.py                   # Test files
```

## 🧪 Testing

Run the complete test suite:

```bash
python test_complete_app.py
```

Test individual modules:

```bash
python test_emotion.py      # Test emotion analysis
python test_memory.py       # Test memory storage
python test_healing.py      # Test healing generation
```

## 🔒 Privacy Protection

- **Local Storage**: All data is stored locally, not uploaded to any server
- **Fully Private**: Only the user can access memory content
- **Controllable Deletion**: Users can delete any memory data at any time
- **No Tracking**: No user behavior data is collected

## 🤝 Contribution Guide

Contributions are welcome! Report issues or suggest improvements.

1. Fork the project
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details

## 🙏 Acknowledgements

- **NLTK**: Natural Language Toolkit
- **Streamlit**: Rapid data app framework
- **TextBlob**: Simple text processing library
- **Plotly**: Interactive visualization library

---

> 💝 "In the deepest night, we all need a ray of light. Midnight Echo, may it be that light in your heart."

*Midnight Echo - Let every echo in the midnight become the beginning of healing.*
