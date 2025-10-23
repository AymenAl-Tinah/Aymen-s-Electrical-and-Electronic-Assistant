"""
═══════════════════════════════════════════════════════════════════════════════
    ELECTRONIC COMPONENT ANALYSIS SYSTEM - CONFIGURATION
    Professional AI-Powered Engineering Design Assistant
═══════════════════════════════════════════════════════════════════════════════
"""

# ═══════════════════════════════════════════════════════════════════════════
# 🔑 API CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY_HERE"  # Get from: https://makersuite.google.com/app/apikey
GEMINI_MODEL = "gemini-1.5-flash"  # Free tier model with vision capabilities

# ═══════════════════════════════════════════════════════════════════════════
# 💬 CHAT & SESSION LIMITS
# ═══════════════════════════════════════════════════════════════════════════
MAX_MESSAGES_PER_SESSION = 50  # Maximum messages before requiring new chat
MAX_IMAGE_SIZE_MB = 10  # Maximum image upload size in MB
MAX_IMAGES_PER_UPLOAD = 5  # Maximum number of images per upload

# ═══════════════════════════════════════════════════════════════════════════
# 📁 STORAGE PATHS
# ═══════════════════════════════════════════════════════════════════════════
UPLOAD_FOLDER = "uploads"  # Folder for uploaded images
REPORTS_FOLDER = "reports"  # Folder for generated reports
HISTORY_FOLDER = "history"  # Folder for chat history JSON files
SESSION_FOLDER = "sessions"  # Folder for active session data

# ═══════════════════════════════════════════════════════════════════════════
# 🔒 SECURITY SETTINGS
# ═══════════════════════════════════════════════════════════════════════════
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
SECRET_KEY = "your-secret-key-change-this-in-production"  # Flask secret key
CORS_ENABLED = True  # Enable CORS for development

# ═══════════════════════════════════════════════════════════════════════════
# 🌐 SERVER CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════
HOST = "0.0.0.0"  # Listen on all interfaces
PORT = 5000  # Flask server port
DEBUG = True  # Set to False in production

# ═══════════════════════════════════════════════════════════════════════════
# 📄 REPORT CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════
REPORT_COMPANY_NAME = "AI Engineering Systems"
REPORT_AUTHOR = "AI Design Team"
REPORT_TEMPLATE_STYLE = "professional"  # professional, modern, minimal

# ═══════════════════════════════════════════════════════════════════════════
# 🎨 UI CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════
DEFAULT_THEME = "dark"  # dark or light
ENABLE_ANIMATIONS = True
SHOW_SUGGESTED_QUESTIONS = True

# ═══════════════════════════════════════════════════════════════════════════
# 🔧 ENGINEERING TEAM SIMULATION
# ═══════════════════════════════════════════════════════════════════════════
ENABLE_TEAM_REVIEW = True  # Enable multi-engineer review simulation
SAFETY_ENGINEER_EXPERIENCE = 20  # Years of experience
QUALITY_ENGINEER_EXPERIENCE = 30  # Years of experience
ELECTRICAL_ENGINEER_COUNT = 2  # Number of electrical engineers
ELECTRICAL_ENGINEER_EXPERIENCE = 20  # Years of experience each
