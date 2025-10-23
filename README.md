# Aymen's Electrical Assistant

> **Professional AI-Powered Electronic Component Analysis & Engineering Consultation System**

A sophisticated engineering assistant built with Flask and Google's Gemini AI, designed to provide professional electrical and electronic component analysis, circuit design consultation, and comprehensive engineering documentation.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)](https://flask.palletsprojects.com)
[![Gemini AI](https://img.shields.io/badge/Gemini-AI-orange.svg)](https://ai.google.dev)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🎯 **Overview**

Aymen's Electrical Assistant is a professional-grade AI system that combines advanced computer vision, natural language processing, and engineering expertise to provide comprehensive electrical and electronic component analysis. The system generates IEEE-compliant engineering reports and provides expert consultation on circuit design, safety protocols, and industry best practices.

## 🎥 **Demo Video**

Watch Aymen's Electrical Assistant in action! See how the AI-powered system analyzes electronic components, provides professional engineering consultation, and generates comprehensive reports.

<!-- Upload your video by creating a GitHub issue, drag the video file, and copy the generated link here -->
<!-- Example: https://github.com/user/repo/assets/12345678/video-id.mp4 -->

**📹 [Download Demo Video](./Electrical&Electronics_Assistant_Video.mp4)**

> **To embed the video**: Create a new GitHub issue, drag your `Electrical&Electronics_Assistant_Video.mp4` file into the issue description, copy the generated link (starts with `https://github.com/...assets/...`), and replace the placeholder above.

### **Video Highlights:**
- 🔍 **Component Recognition**: See AI identify electronic components from images
- 💬 **Interactive Consultation**: Watch real-time engineering advice and recommendations
- 📊 **Report Generation**: Observe professional IEEE-compliant report creation
- 🛡️ **Safety Assessment**: View comprehensive electrical safety evaluation
- 🎨 **Modern Interface**: Experience the sleek, responsive user interface

*The video demonstrates the complete workflow from component upload to professional report generation.*

## ✨ **Key Features**

### 🔬 **AI-Powered Analysis**
- **Component Recognition**: Advanced image analysis for electronic component identification
- **Specification Lookup**: Automatic datasheet and specification retrieval
- **Compatibility Assessment**: Component integration and compatibility analysis
- **Performance Evaluation**: Electrical characteristics and performance analysis

### 🛡️ **Safety & Compliance**
- **Electrical Safety Assessment**: Comprehensive hazard identification and mitigation
- **Industry Standards Compliance**: IEEE, NEC, IEC standards verification
- **Risk Analysis**: Professional safety evaluation and recommendations
- **Quality Assurance**: Systematic review and validation processes

### 📊 **Professional Documentation**
- **Dynamic Report Generation**: AI-powered, context-aware engineering reports
- **IEEE Compliance**: Professional engineering documentation standards
- **Code Integration**: Automatic extraction and formatting of code snippets
- **Executive Summaries**: Management-ready technical overviews

### 🎨 **Modern Interface**
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile
- **Dark/Light Themes**: Professional appearance options
- **Real-time Streaming**: ChatGPT-style response animations
- **Drag & Drop Upload**: Intuitive file handling with preview

## 🚀 **Quick Start**

### **Prerequisites**
```bash
Python 3.8+
Google Gemini API Key
Modern Web Browser
```

### **Installation**

1. **Clone Repository**
   ```bash
   git clone https://github.com/AymenAl-Tinah/Aymen-s-Electrical-and-Electronic-Assistant.git
   cd Aymen-s-Electrical-and-Electronic-Assistant
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API**
   ```bash
   cp config.example.py config.py
   # Edit config.py and add your Gemini API key
   ```

4. **Launch Application**
   ```bash
   python run.py
   ```

5. **Access Interface**
   ```
   Open: http://localhost:5000
   ```

## ⚙️ **Configuration**

### **API Setup**
```python
# config.py
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY_HERE"
DEFAULT_MODEL = "gemini-1.5-flash"  # Recommended for free tier
MAX_IMAGE_SIZE_MB = 10
```

### **Professional Branding**
```python
REPORT_COMPANY_NAME = "Aymen's Labs"
REPORT_AUTHOR = "Aymen's Electrical and Electronic Assistant"
REPORT_TEMPLATE_STYLE = "professional"
```

## 📋 **System Architecture**

### **Backend Components**
```
app.py                          # Main Flask application & API endpoints
advanced_report_generator.py    # AI-powered report generation system
config.py                      # Configuration management
run.py                         # Application startup script
```

### **Frontend Structure**
```
templates/index.html           # Main user interface
static/css/styles.css         # Professional styling & themes
static/js/app.js              # Interactive functionality
```

### **Data Management**
```
sessions/                     # Active user sessions
history/                      # Conversation archives
reports/                      # Generated engineering reports
uploads/                      # Temporary image storage
```

## 🔧 **Usage Guide**

### **Component Analysis Workflow**
1. **Upload Images** → Drag & drop or browse component images
2. **AI Analysis** → Receive instant identification and specifications
3. **Expert Consultation** → Ask technical questions and get professional advice
4. **Generate Reports** → Create comprehensive engineering documentation

### **Report Generation**
- **Minimum Requirement**: 3 user interactions
- **Dynamic Sections**: Content adapts based on conversation topics
- **Professional Format**: IEEE-compliant engineering documentation
- **Code Integration**: Automatic extraction from conversations

### **Advanced Features**
- **Multi-Model Support**: Choose optimal AI model for task complexity
- **Safety Assessment**: Context-aware electrical safety recommendations
- **Quality Review**: Professional engineering validation processes
- **Standards Compliance**: Industry standard verification and documentation

## 🛡️ **Safety & Security**

### **Data Protection**
- **Session-Based Storage**: No permanent user data retention
- **Automatic Cleanup**: Temporary files removed after processing
- **Secure API Communication**: Encrypted data transmission
- **Input Validation**: Comprehensive file and data sanitization

### **Professional Standards**
- **Engineering Ethics**: Responsible AI recommendations and disclaimers
- **Safety Emphasis**: Electrical safety prioritized in all recommendations
- **Quality Assurance**: Systematic review and validation processes
- **Documentation Standards**: Complete audit trails and professional documentation

## 📊 **Performance & Scalability**

### **Optimization Features**
- **Intelligent Model Selection**: Automatic optimization based on task requirements
- **Image Processing**: Efficient compression and optimization
- **Session Management**: Scalable user session handling
- **Resource Management**: Automatic cleanup and memory optimization

### **Monitoring & Logging**
- **System Status**: Real-time API and system health monitoring
- **Error Handling**: Graceful degradation and comprehensive error recovery
- **Performance Metrics**: Built-in performance tracking and optimization
- **Audit Trails**: Complete logging for professional accountability

## 🤝 **Contributing**

We welcome contributions from the engineering and developer community!

### **Development Setup**
```bash
# Fork and clone the repository
git clone https://github.com/AymenAl-Tinah/Aymen-s-Electrical-and-Electronic-Assistant.git
cd Aymen-s-Electrical-and-Electronic-Assistant

# Install development dependencies
pip install -r requirements.txt

# Create feature branch
git checkout -b feature/your-amazing-feature

# Make changes and commit
git commit -m "Add your amazing feature"

# Push and create pull request
git push origin feature/your-amazing-feature
```

### **Contribution Guidelines**
- Follow PEP 8 Python style guidelines
- Include comprehensive documentation
- Add unit tests for new features
- Ensure professional engineering standards
- Maintain security and safety focus

## 📄 **License**

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for complete details.

## 🏆 **Professional Standards**

### **Engineering Compliance**
- **IEEE Standards**: Professional engineering documentation compliance
- **Safety Protocols**: Electrical safety and hazard mitigation emphasis
- **Quality Assurance**: Systematic review and validation processes
- **Professional Ethics**: Responsible AI recommendations and proper disclaimers

### **Industry Recognition**
- **Professional Grade**: Suitable for commercial and industrial applications
- **Educational Use**: Appropriate for engineering education and training
- **Research Applications**: Supports academic and research activities
- **Consulting Services**: Professional engineering consultation capabilities

## 📞 **Support & Contact**

### **Technical Support**
- **Documentation**: Comprehensive inline documentation and comments
- **GitHub Issues**: Bug reports and feature requests
- **Community Discussions**: Technical questions and implementation guidance

### **Professional Services**
For professional engineering consultation, custom implementations, or commercial licensing, please contact Aymen's Labs.

---

<div align="center">

**🔬 Built with Professional Engineering Excellence**

**⚡ Powered by Aymen's Labs**

*Professional Electrical and Electronic Design Assistance*

</div>
