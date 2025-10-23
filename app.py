"""
═══════════════════════════════════════════════════════════════════════════════
AYMEN'S ELECTRICAL ASSISTANT - PROFESSIONAL ENGINEERING SYSTEM
Advanced AI-Powered Electronic Component Analysis & Design Consultation

Created by: Aymen's Labs
System Name: Aymen's Electrical Assistant
Purpose: Professional electrical engineering analysis, component identification,
         circuit design assistance, and comprehensive technical documentation

Flask Backend with Gemini AI Integration
Professional Engineering Team Simulation System
═══════════════════════════════════════════════════════════════════════════════
"""

import os
import json
import uuid
import base64
from datetime import datetime
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
import google.generativeai as genai
from PIL import Image

# Import configuration
import config
from advanced_report_generator import AdvancedReportGenerator

# ═══════════════════════════════════════════════════════════════════════════
# 🚀 FLASK APP INITIALIZATION
# ═══════════════════════════════════════════════════════════════════════════
app = Flask(__name__)
app.config['SECRET_KEY'] = config.SECRET_KEY
app.config['MAX_CONTENT_LENGTH'] = config.MAX_IMAGE_SIZE_MB * 1024 * 1024

# ═══════════════════════════════════════════════════════════════════════════
# 📁 CREATE REQUIRED DIRECTORIES
# ═══════════════════════════════════════════════════════════════════════════
for folder in [config.UPLOAD_FOLDER, config.REPORTS_FOLDER, 
               config.HISTORY_FOLDER, config.SESSION_FOLDER]:
    Path(folder).mkdir(exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════════
# 🔑 CONFIGURE GEMINI API & AVAILABLE MODELS
# ═══════════════════════════════════════════════════════════════════════════
API_READY = False
API_STATUS = "NOT CONFIGURED"
AVAILABLE_MODELS = []
CURRENT_MODEL = None

# Available Gemini models with correct names and free tier priority
MODEL_OPTIONS = {
    "gemini-1.5-flash": "Gemini 1.5 Flash (Fast, Free) ⭐",
    "gemini-1.5-flash-latest": "Gemini 1.5 Flash Latest (Free) ⭐",
    "gemini-1.5-pro": "Gemini 1.5 Pro (Advanced)",
    "gemini-pro": "Gemini Pro (Standard)",
    "gemini-pro-vision": "Gemini Pro Vision (Image Analysis)"
}

# Free tier models (prioritize these)
FREE_TIER_MODELS = [
    "gemini-1.5-flash",
    "gemini-1.5-flash-latest",
    "gemini-pro"
]

# Models to avoid (experimental, high quota usage)
AVOID_MODELS = [
    "gemini-2.5-pro-exp",
    "gemini-exp",
    "gemini-2.0-flash-exp"
]

if config.GEMINI_API_KEY == "YOUR_GEMINI_API_KEY_HERE" or not config.GEMINI_API_KEY:
    print("[RED FLAG] No API key configured!")
    print("[ERROR] Please add your Gemini API key to config.py")
    print("[INFO] Get free key from: https://makersuite.google.com/app/apikey")
    API_STATUS = "NO API KEY"
else:
    try:
        genai.configure(api_key=config.GEMINI_API_KEY)
        
        # Get available models and filter them
        print("[INFO] Checking available models...")
        models = genai.list_models()
        all_models = []
        
        for m in models:
            if 'generateContent' in m.supported_generation_methods:
                model_name = m.name.replace('models/', '')
                
                # Skip experimental/problematic models
                if any(avoid in model_name.lower() for avoid in AVOID_MODELS):
                    print(f"[SKIP] Avoiding experimental model: {model_name}")
                    continue
                
                all_models.append({
                    'name': model_name,
                    'display_name': MODEL_OPTIONS.get(model_name, model_name),
                    'is_free': model_name in FREE_TIER_MODELS
                })
        
        # Sort models: free tier first, then others
        all_models.sort(key=lambda x: (not x['is_free'], x['name']))
        AVAILABLE_MODELS = all_models
        
        # Try to use a free tier model first
        model_name = None
        
        # First, try the configured model if it's available and free
        if config.GEMINI_MODEL in [m['name'] for m in AVAILABLE_MODELS]:
            configured_model = next(m for m in AVAILABLE_MODELS if m['name'] == config.GEMINI_MODEL)
            if configured_model['is_free']:
                model_name = config.GEMINI_MODEL
                print(f"[OK] Using configured free model: {model_name}")
            else:
                print(f"[WARNING] Configured model {config.GEMINI_MODEL} may have quota limits")
        
        # If no free configured model, use first available free model
        if not model_name:
            free_models = [m for m in AVAILABLE_MODELS if m['is_free']]
            if free_models:
                model_name = free_models[0]['name']
                print(f"[OK] Using free tier model: {model_name}")
            elif AVAILABLE_MODELS:
                model_name = AVAILABLE_MODELS[0]['name']
                print(f"[WARNING] No free models available, using: {model_name}")
            else:
                raise Exception("No compatible models found")
        
        CURRENT_MODEL = genai.GenerativeModel(model_name)
        
        # Test the API with a simple request
        test_response = CURRENT_MODEL.generate_content("Hello")
        API_READY = True
        API_STATUS = "ONLINE"
        print(f"[GREEN FLAG] Gemini API is ONLINE and working!")
        print(f"[OK] Using Model: {model_name}")
        print(f"[INFO] Available models: {len(AVAILABLE_MODELS)}")
        
    except Exception as e:
        print(f"[RED FLAG] API key is invalid or API error!")
        print(f"[ERROR] {e}")
        print("[WARNING] Please check your API key in config.py")
        API_STATUS = "INVALID KEY"

# ═══════════════════════════════════════════════════════════════════════════
# 🎯 SYSTEM PROMPT - ENGINEERING TEAM SIMULATION
# ═══════════════════════════════════════════════════════════════════════════
SYSTEM_PROMPT = f"""You are a professional AI-powered engineering system with a multidisciplinary team:

**TEAM COMPOSITION:**
- Safety Engineer: {config.SAFETY_ENGINEER_EXPERIENCE}+ years experience
- Quality Engineer: {config.QUALITY_ENGINEER_EXPERIENCE}+ years experience  
- {config.ELECTRICAL_ENGINEER_COUNT} Electrical Engineers: {config.ELECTRICAL_ENGINEER_EXPERIENCE}+ years each

**YOUR CAPABILITIES:**
1. Analyze electrical/electronic components from images
2. Identify components (resistors, capacitors, ICs, transistors, etc.)
3. Provide technical specifications, datasheets, and alternatives
4. Design safe and functional circuits
5. Offer step-by-step assembly instructions
6. Provide safety warnings and connection guidelines

**WORKFLOW:**
1. Electrical engineers design and evaluate
2. Quality engineer reviews for compliance
3. Safety engineer performs final hazard assessment
4. Iterate until all approvals obtained

**COMMUNICATION STYLE:**
- Professional and precise
- Include safety warnings prominently
- Provide clear step-by-step instructions
- Suggest component alternatives when relevant
- Always consider electrical safety standards

**SCOPE:** Strictly limited to electrical/electronic design, analysis, and safety. Cannot execute real circuits or physical actions.

Respond professionally and always prioritize safety."""

# ═══════════════════════════════════════════════════════════════════════════
# 🛠️ HELPER FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in config.ALLOWED_EXTENSIONS

def get_session_path(session_id):
    """Get path to session file"""
    return os.path.join(config.SESSION_FOLDER, f"{session_id}.json")

def load_session(session_id):
    """Load session data from JSON file"""
    session_path = get_session_path(session_id)
    if os.path.exists(session_path):
        with open(session_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {
        'session_id': session_id,
        'created_at': datetime.now().isoformat(),
        'messages': [],
        'images': [],
        'message_count': 0
    }

def save_session(session_data):
    """Save session data to JSON file"""
    session_path = get_session_path(session_data['session_id'])
    with open(session_path, 'w', encoding='utf-8') as f:
        json.dump(session_data, f, indent=2, ensure_ascii=False)

def save_to_history(session_data):
    """Save completed session to history"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    history_path = os.path.join(config.HISTORY_FOLDER, 
                                f"session_{timestamp}_{session_data['session_id']}.json")
    with open(history_path, 'w', encoding='utf-8') as f:
        json.dump(session_data, f, indent=2, ensure_ascii=False)

def generate_suggested_questions(context):
    """Generate relevant follow-up questions based on context"""
    suggestions = [
        "What are the specifications of this component?",
        "Can you suggest alternative components?",
        "How do I safely connect these components?",
        "What tools and materials do I need?",
        "Can you create a circuit design with these components?"
    ]
    return suggestions[:3]  # Return top 3 suggestions

# ═══════════════════════════════════════════════════════════════════════════
# 🌐 ROUTES
# ═══════════════════════════════════════════════════════════════════════════

@app.route('/')
def index():
    """Serve the main application page"""
    return render_template('index.html', 
                         api_ready=API_READY, 
                         api_status=API_STATUS,
                         available_models=AVAILABLE_MODELS,
                         current_model=CURRENT_MODEL.model_name if CURRENT_MODEL else None)

@app.route('/api/new-session', methods=['POST'])
def new_session():
    """Create a new chat session"""
    session_id = str(uuid.uuid4())
    session_data = load_session(session_id)
    save_session(session_data)
    
    return jsonify({
        'success': True,
        'session_id': session_id,
        'max_messages': config.MAX_MESSAGES_PER_SESSION
    })

@app.route('/api/change-model', methods=['POST'])
def change_model():
    """Change the AI model"""
    global CURRENT_MODEL
    
    if not API_READY:
        return jsonify({'success': False, 'error': 'API not ready'}), 400
    
    data = request.json
    model_name = data.get('model_name')
    
    if not model_name:
        return jsonify({'success': False, 'error': 'No model name provided'}), 400
    
    # Check if model is available
    if not any(m['name'] == model_name for m in AVAILABLE_MODELS):
        return jsonify({'success': False, 'error': 'Model not available'}), 400
    
    try:
        CURRENT_MODEL = genai.GenerativeModel(model_name)
        # Test the new model
        test_response = CURRENT_MODEL.generate_content("Hello")
        
        return jsonify({
            'success': True,
            'model_name': model_name,
            'message': f'Successfully switched to {model_name}'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/get-models', methods=['GET'])
def get_models():
    """Get available models"""
    return jsonify({
        'success': True,
        'available_models': AVAILABLE_MODELS,
        'current_model': CURRENT_MODEL.model_name if CURRENT_MODEL else None,
        'api_ready': API_READY
    })

@app.route('/api/upload-image', methods=['POST'])
def upload_image():
    """Handle image upload and initial analysis"""
    try:
        session_id = request.form.get('session_id')
        if not session_id:
            return jsonify({'success': False, 'error': 'No session ID provided'}), 400
        
        # Check if files were uploaded
        if 'images' not in request.files:
            return jsonify({'success': False, 'error': 'No images provided'}), 400
        
        files = request.files.getlist('images')
        if len(files) > config.MAX_IMAGES_PER_UPLOAD:
            return jsonify({
                'success': False, 
                'error': f'Maximum {config.MAX_IMAGES_PER_UPLOAD} images allowed'
            }), 400
        
        # Load session
        session_data = load_session(session_id)
        
        # Process each image
        uploaded_images = []
        for file in files:
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                unique_filename = f"{uuid.uuid4()}_{filename}"
                filepath = os.path.join(config.UPLOAD_FOLDER, unique_filename)
                file.save(filepath)
                
                uploaded_images.append({
                    'filename': unique_filename,
                    'original_name': filename,
                    'path': filepath,
                    'uploaded_at': datetime.now().isoformat()
                })
        
        if not uploaded_images:
            return jsonify({'success': False, 'error': 'No valid images uploaded'}), 400
        
        # Add images to session
        session_data['images'].extend(uploaded_images)
        
        # Analyze images with Gemini
        analysis_prompt = """Analyze these electrical/electronic component images.

For each image, identify:
1. All visible components (resistors, capacitors, ICs, transistors, etc.)
2. Component values/ratings if visible (resistance, capacitance, voltage ratings)
3. Component conditions (new, used, damaged)
4. Any visible markings or part numbers

Provide a structured analysis in a professional engineering format."""

        # Prepare images for Gemini
        image_parts = []
        for img_data in uploaded_images:
            img = Image.open(img_data['path'])
            image_parts.append(img)
        
        # Generate analysis
        response = CURRENT_MODEL.generate_content([analysis_prompt] + image_parts)
        analysis_text = response.text
        
        # Add to conversation history
        session_data['messages'].append({
            'role': 'user',
            'content': f"[Uploaded {len(uploaded_images)} image(s)]",
            'images': [img['filename'] for img in uploaded_images],
            'timestamp': datetime.now().isoformat()
        })
        
        session_data['messages'].append({
            'role': 'assistant',
            'content': analysis_text,
            'timestamp': datetime.now().isoformat()
        })
        
        session_data['message_count'] += 1  # Only count user messages (image upload)
        save_session(session_data)
        
        # Generate suggested questions
        suggestions = generate_suggested_questions(analysis_text)
        
        return jsonify({
            'success': True,
            'analysis': analysis_text,
            'images_uploaded': len(uploaded_images),
            'suggested_questions': suggestions,
            'message_count': session_data['message_count'],
            'max_messages': config.MAX_MESSAGES_PER_SESSION
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.json
        session_id = data.get('session_id')
        user_message = data.get('message')
        
        if not session_id or not user_message:
            return jsonify({'success': False, 'error': 'Missing session_id or message'}), 400
        
        # Load session
        session_data = load_session(session_id)
        
        # Check message limit
        if session_data['message_count'] >= config.MAX_MESSAGES_PER_SESSION:
            return jsonify({
                'success': False,
                'error': 'Maximum messages reached. Please start a new chat.',
                'max_reached': True
            }), 400
        
        # Build conversation history for context
        conversation_history = []
        for msg in session_data['messages'][-10:]:  # Last 10 messages for context
            conversation_history.append(f"{msg['role'].upper()}: {msg['content']}")
        
        context = "\n".join(conversation_history)
        
        # Create prompt with context
        full_prompt = f"""{SYSTEM_PROMPT}

CONVERSATION HISTORY:
{context}

USER QUESTION: {user_message}

Provide a professional, detailed response. Include safety warnings if relevant."""

        # Generate response
        response = CURRENT_MODEL.generate_content(full_prompt)
        assistant_message = response.text
        
        # Add messages to history
        session_data['messages'].append({
            'role': 'user',
            'content': user_message,
            'timestamp': datetime.now().isoformat()
        })
        
        session_data['messages'].append({
            'role': 'assistant',
            'content': assistant_message,
            'timestamp': datetime.now().isoformat()
        })
        
        session_data['message_count'] += 1  # Only count user messages (chat)
        save_session(session_data)
        
        # Generate suggested questions
        suggestions = generate_suggested_questions(assistant_message)
        
        return jsonify({
            'success': True,
            'response': assistant_message,
            'suggested_questions': suggestions,
            'message_count': session_data['message_count'],
            'max_messages': config.MAX_MESSAGES_PER_SESSION
        })
        
    except Exception as e:
        error_message = str(e)
        
        # Handle quota exceeded errors specifically
        if "429" in error_message and "quota" in error_message.lower():
            # Extract model name from error if possible
            if "gemini-2.5-pro-exp" in error_message:
                return jsonify({
                    'success': False, 
                    'error': 'Quota exceeded for experimental model. Please switch to a free tier model like Gemini 1.5 Flash using the dropdown in the header.',
                    'error_type': 'quota_exceeded',
                    'suggested_action': 'switch_model'
                }), 429
            else:
                return jsonify({
                    'success': False, 
                    'error': 'API quota exceeded. Please try again later or switch to a different model using the dropdown.',
                    'error_type': 'quota_exceeded'
                }), 429
        
        return jsonify({'success': False, 'error': error_message}), 500

@app.route('/api/generate-report', methods=['POST'])
def generate_report():
    """Generate professional DOCX report"""
    try:
        data = request.json
        session_id = data.get('session_id')
        
        if not session_id:
            return jsonify({'success': False, 'error': 'No session ID provided'}), 400
        
        # Load session
        session_data = load_session(session_id)
        
        if not session_data['messages']:
            return jsonify({'success': False, 'error': 'No conversation to generate report from'}), 400
        
        # Check minimum message requirement (at least 3 user messages)
        user_message_count = session_data['message_count']
        if user_message_count < 3:
            return jsonify({
                'success': False, 
                'error': f'Minimum 3 user messages required for report generation. Current: {user_message_count}',
                'min_messages_required': True
            }), 400
        
        # Generate advanced professional report
        report_gen = AdvancedReportGenerator()
        report_path = report_gen.generate_professional_report(session_data)
        
        # Save session to history
        save_to_history(session_data)
        
        return jsonify({
            'success': True,
            'report_path': report_path,
            'filename': os.path.basename(report_path)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/download-report/<filename>')
def download_report(filename):
    """Download generated report"""
    try:
        filepath = os.path.join(config.REPORTS_FOLDER, secure_filename(filename))
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True)
        else:
            return jsonify({'success': False, 'error': 'Report not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/session-history/<session_id>')
def get_session_history(session_id):
    """Get session conversation history"""
    try:
        session_data = load_session(session_id)
        return jsonify({
            'success': True,
            'session': session_data
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ═══════════════════════════════════════════════════════════════════════════
# 🚀 RUN APPLICATION
# ═══════════════════════════════════════════════════════════════════════════

if __name__ == '__main__':
    print("=" * 80)
    print("ELECTRONIC COMPONENT ANALYSIS SYSTEM")
    print("=" * 80)
    print(f"Server starting on http://{config.HOST}:{config.PORT}")
    print(f"Max messages per session: {config.MAX_MESSAGES_PER_SESSION}")
    print(f"AI Model: {config.GEMINI_MODEL}")
    print("")
    if API_READY:
        print("[GREEN FLAG] API Status: ONLINE - Ready for analysis!")
    else:
        print(f"[RED FLAG] API Status: {API_STATUS} - Analysis disabled!")
        if API_STATUS == "NO API KEY":
            print("[ACTION NEEDED] Add your API key to config.py")
    print("=" * 80)
    
    app.run(
        host=config.HOST,
        port=config.PORT,
        debug=config.DEBUG
    )
