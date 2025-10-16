# 🎯 Toxicity Analyzer

A standalone Python application for detecting and analyzing toxic comments with severity levels and attribute detection.

## ✨ Features

- ✅ Basic toxicity detection - Classify text into 4 severity levels
- ✅ Attribute detection - Identify specific types of toxic language
- ✅ Obfuscation handling - Detect masked/obfuscated profanity
- ✅ Sentence splitting - Automatically split and analyze each sentence
- ✅ Batch analysis - Analyze multiple texts efficiently
- ✅ Performance metrics - Built-in performance testing
- ✅ Real-world scenarios - Test on YouTube, social media, support tickets

## 📊 Severity Levels

- 🟢 Level 0: Clean - No toxicity
- 🟡 Level 1: Low - Mild negativity
- 🟠 Level 2: Medium - Moderate toxicity
- 🔴 Level 3: High - Severe toxicity

## 🚀 Quick Start

### Installation
```bash
git clone https://github.com/YOUR-USERNAME/toxicity-analyzer.git
cd toxicity-analyzer

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

### Run Demo
```bash
python demo.py
```

## 💻 Usage
```python
from app_enhanced import ToxicityAnalyzer

analyzer = ToxicityAnalyzer()
result = analyzer.classify_sentence("You're so dumb")
print(result['Severity'])  # Output: 1
print(result['Specific_Attributes'])  # Output: ['Insults']
```

## 🔍 Detected Attributes

- Profanity
- Violence
- Hate Speech
- Aggression
- Insults
- Judgmental Language
- Disrespectful Comments
- Sarcasm
- Agitation

## 📄 License

MIT License - see LICENSE file

## 🤝 Contributing

Contributions welcome! Open an issue or pull request.
