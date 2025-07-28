# 🖼️ Adobe Stock Image Processor

<div align="center">

**A powerful Streamlit web application that uses Google's Gemini AI to automatically generate optimized titles, keywords, and descriptions for Adobe Stock image submissions.**

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Google AI](https://img.shields.io/badge/Google%20AI-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)

![App Screenshot](https://i.postimg.cc/8kn1Qxgz/Adobe-Stock-Image-Processor.png)

</div>

## ✨ Features

<table>
<tr>
<td>

**🤖 AI-Powered Analysis**
- Uses Google's Gemini 1.5 Flash model
- Intelligent image understanding
- Context-aware content generation

</td>
<td>

**📦 Batch Processing**
- Upload multiple images at once
- Process images simultaneously
- Efficient workflow management

</td>
</tr>
<tr>
<td>

**🔧 Customizable Keywords**
- Generate 5-50 keywords per image
- Tailored to your specific needs
- Commercial-focused suggestions

</td>
<td>

**📈 Stock-Optimized Content**
- Adobe Stock formatted output
- SEO-optimized titles and descriptions
- Market-ready content generation

</td>
</tr>
<tr>
<td>

**💾 Export Results**
- Download as text files
- Easy copy-paste functionality
- Organized output format

</td>
<td>

**🔒 Secure API Handling**
- Session-only API key storage
- No permanent data retention
- Privacy-focused design

</td>
</tr>
</table>

## 🛠️ Installation

<details>
<summary><b>📋 Prerequisites</b></summary>

- Python 3.7 or higher
- pip package manager
- Valid Google Gemini AI API Key
- Internet connection

</details>

### 🚀 Quick Start

```bash
# 1️⃣ Clone the Repository
git clone https://github.com/chiran-official/adobe-stock-image-processor.git
cd adobe-stock-image-processor

# 2️⃣ Create Virtual Environment (Recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate

# 3️⃣ Install Dependencies
pip install -r requirements.txt

# 4️⃣ Run the Application
streamlit run app.py
```

### 🔑 Get Your Gemini AI API Key

<div align="center">

| Step | Action |
|------|--------|
| 1️⃣ | Visit [Google AI Studio](https://makersuite.google.com/) |
| 2️⃣ | Create a new project or select existing one |
| 3️⃣ | Navigate to API Keys section |
| 4️⃣ | Generate new API key |
| 5️⃣ | Copy and securely store your key |

</div>

> ⚠️ **Important**: Keep your API key secure and never commit it to version control!

## 🎯 Usage

### 🚀 Launch the Application
```bash
streamlit run app.py
```
The app will open automatically at `http://localhost:8501`

### 📖 Step-by-Step Guide

<div align="center">

```mermaid
graph TD
    A[🔑 Enter API Key] --> B[⚙️ Set Keywords Count]
    B --> C[📤 Upload Images]
    C --> D[🖱️ Click Process]
    D --> E[📊 View Results]
    E --> F[💾 Download Results]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
    style F fill:#f1f8e9
```

</div>

| Step | Description | Details |
|------|-------------|---------|
| **1️⃣** | **Enter API Key** | Input your Gemini AI API key in the secure field |
| **2️⃣** | **Configure Settings** | Choose keyword count (5-50) using the slider |
| **3️⃣** | **Upload Images** | Select single or multiple images (JPG, JPEG, PNG) |
| **4️⃣** | **Process Images** | Click the "Process" button for each uploaded image |
| **5️⃣** | **Review Results** | View generated titles, keywords, and descriptions |
| **6️⃣** | **Export Content** | Download results as text files for Adobe Stock |

### 🖼️ Supported Image Formats
- **JPEG** (.jpg, .jpeg)
- **PNG** (.png)
- **Maximum file size**: As per Streamlit's default limits

## 📁 Project Structure

```
adobe-stock-image-processor/
│
├── 📄 app.py                 # Main Streamlit application
├── 📋 requirements.txt       # Python dependencies
├── 📖 README.md             # Project documentation (you're here!)
├── 📜 LICENSE               # MIT License
├── 🚫 .gitignore           # Git ignore rules
└── 📂 assets/              # Screenshots and demo images
    └── 🖼️ screenshot.png
```

## ⚙️ Configuration

<div align="center">

| Setting | Default Value | Range/Options |
|---------|---------------|---------------|
| **AI Model** | Gemini 1.5 Flash | Fixed |
| **Keywords Count** | 25 | 5-50 |
| **Title Length** | 10 words max | Fixed |
| **Description Length** | 50-100 words | Fixed |
| **Image Formats** | JPG, JPEG, PNG | Fixed |

</div>

## 📋 Generated Content Format

<details>
<summary><b>📝 Content Structure</b></summary>

### 🏷️ Title
- **Length**: Maximum 10 words
- **Style**: Concise and marketable
- **Optimization**: SEO-friendly for Adobe Stock
- **Example**: `"Professional Business Team Meeting Conference Room"`

### 🔖 Keywords
- **Quantity**: Customizable (5-50 keywords)
- **Format**: Comma-separated
- **Coverage**: Subjects, themes, styles, colors, commercial uses
- **Example**: `business, team, meeting, professional, conference, corporate, collaboration, office, discussion, strategy`

### 📖 Description
- **Length**: 50-100 words
- **Content**: Visual details, context, mood, setting
- **Focus**: Commercial applications and usage scenarios
- **Example**: `Professional business team engaged in strategic planning meeting in modern conference room. Diverse group of colleagues collaborating around conference table with documents and laptops. Bright, contemporary office environment perfect for corporate communications, teamwork concepts, and business presentation materials.`

</details>

## 🛡️ Security & Privacy

<div align="center">

| Security Feature | Implementation | Benefit |
|------------------|----------------|---------|
| 🔐 **API Key Security** | Session-only storage | No permanent key storage |
| 🚫 **No Data Retention** | Zero persistent storage | Complete privacy protection |
| 💻 **Local Processing** | Client-side execution | Your data stays with you |
| 🔒 **Secure Input** | Password field type | Hidden API key input |

</div>

> 🛡️ **Privacy First**: Your images and generated content are never permanently stored. All processing happens locally on your machine during the session only.

## 🤝 Contributing

We welcome contributions! Here's how you can help improve the project:

<details>
<summary><b>🚀 Getting Started with Contributions</b></summary>

### 🔧 Development Setup
```bash
# 1. Fork the repository on GitHub
# 2. Clone your fork
git clone https://github.com/your-username/adobe-stock-image-processor.git

# 3. Create a feature branch
git checkout -b feature/amazing-feature

# 4. Make your changes and commit
git commit -m 'Add some amazing feature'

# 5. Push to your branch
git push origin feature/amazing-feature

# 6. Open a Pull Request
```

### 📋 Contribution Guidelines
- Follow PEP 8 style guidelines
- Add comments for complex logic
- Update documentation for new features
- Test your changes thoroughly
- Write clear commit messages

</details>

### 🎯 Ways to Contribute
- 🐛 **Bug Reports**: Found an issue? Let us know!
- 💡 **Feature Requests**: Have ideas? Share them!
- 📚 **Documentation**: Help improve our docs
- 🧪 **Testing**: Help us test new features
- 💻 **Code**: Submit bug fixes and new features

## 📄 License

<div align="center">

**This project is licensed under the MIT License**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

*See the [LICENSE](LICENSE) file for details*

</div>

## 🙏 Acknowledgments

<div align="center">

**Special Thanks To:**

| Organization | Contribution |
|--------------|-------------|
| 🧠 **Google AI Team** | Powerful Gemini models and API |
| 🚀 **Streamlit Team** | Excellent web app framework |
| 📸 **Adobe Stock** | Platform for creative professionals |
| 🌟 **Open Source Community** | Inspiration and support |

</div>

## 📞 Support & Contact

<div align="center">

**Need Help? We're Here for You!**

[![GitHub Issues](https://img.shields.io/badge/GitHub-Issues-red?style=for-the-badge&logo=github)](https://github.com/chiran-official/adobe-stock-image-processor/issues)
[![Email](https://img.shields.io/badge/Email-Support-blue?style=for-the-badge&logo=gmail)](mailto:your.email@example.com)

</div>

### 🆘 Getting Support

| Type | Where to Go | Response Time |
|------|-------------|---------------|
| 🐛 **Bug Reports** | [GitHub Issues](https://github.com/chiran-official/adobe-stock-image-processor/issues) | 24-48 hours |
| 💡 **Feature Requests** | [GitHub Issues](https://github.com/chiran-official/adobe-stock-image-processor/issues) | 2-3 days |
| ❓ **General Questions** | [GitHub Discussions](https://github.com/chiran-official/adobe-stock-image-processor/discussions) | 1-2 days |
| 🔧 **Technical Issues** | Email or GitHub Issues | 24 hours |

## 🔄 Version History & Changelog

<details>
<summary><b>📋 Release History</b></summary>

### 🎉 v1.0.0 - Initial Release
**Release Date**: January 2025

#### ✨ Features Added
- ✅ Gemini 1.5 Flash integration
- ✅ Batch image processing
- ✅ Customizable keyword generation (5-50 keywords)
- ✅ Adobe Stock optimized output format
- ✅ Secure API key handling
- ✅ Export functionality for generated content
- ✅ Responsive web interface

#### 🔧 Technical Details
- **AI Model**: Google Gemini 1.5 Flash
- **Framework**: Streamlit 1.28.0
- **Python**: 3.7+ support
- **Dependencies**: Minimal and secure

</details>

## 🚀 Future Roadmap

<div align="center">

```mermaid
timeline
    title Development Roadmap
    
    section Current
        v1.0.0 : Basic functionality
               : Gemini AI integration
               : Export features
    
    section Q2 2025
        v1.1.0 : Multiple AI models
               : Enhanced templates
               : Batch export
    
    section Q3 2025
        v1.2.0 : Advanced analytics
               : Performance metrics
               : API integration
    
    section Q4 2025
        v2.0.0 : Enterprise features
               : Team collaboration
               : Cloud deployment
```

</div>

---

<div align="center">

**🎨 Created with ❤️ by [Chiran.S](https://github.com/chiran-official)**

[![GitHub](https://img.shields.io/badge/GitHub-chiran--official-black?style=for-the-badge&logo=github)](https://github.com/chiran-official)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/chiran-subasinghe)

**⭐ Star this repository if you find it helpful!**

*Made with passion for the creative community* 🎨

</div>
