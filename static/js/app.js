/* ═══════════════════════════════════════════════════════════════════════════
   ELECTRONIC COMPONENT ANALYSIS SYSTEM - JAVASCRIPT
   Frontend Application Logic
   ═══════════════════════════════════════════════════════════════════════════ */

// ═══════════════════════════════════════════════════════════════════════════
// GLOBAL STATE
// ═══════════════════════════════════════════════════════════════════════════

let currentSessionId = null;
let messageCount = 0;
let maxMessages = 50;
let selectedFiles = [];

// ═══════════════════════════════════════════════════════════════════════════
// DOM ELEMENTS
// ═══════════════════════════════════════════════════════════════════════════

const themeToggle = document.getElementById('themeToggle');
const welcomeScreen = document.getElementById('welcomeScreen');
const chatInterface = document.getElementById('chatInterface');
const startBtn = document.getElementById('startBtn');
const newSessionBtn = document.getElementById('newSessionBtn');
const sessionInfo = document.getElementById('sessionInfo');
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const browseBtn = document.getElementById('browseBtn');
const imagePreview = document.getElementById('imagePreview');
const uploadSection = document.getElementById('uploadSection');
const chatMessages = document.getElementById('chatMessages');
const loadingAnimation = document.getElementById('loadingAnimation');
const suggestedQuestions = document.getElementById('suggestedQuestions');
const suggestionsContainer = document.getElementById('suggestionsContainer');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const generateReportBtn = document.getElementById('generateReportBtn');
const messageCountSpan = document.getElementById('messageCount');
const maxMessagesSpan = document.getElementById('maxMessages');
const maxMessagesModal = document.getElementById('maxMessagesModal');
const modalNewSessionBtn = document.getElementById('modalNewSessionBtn');
const modelSelect = document.getElementById('modelSelect');
const apiStatus = document.getElementById('apiStatus');

// ═══════════════════════════════════════════════════════════════════════════
// THEME MANAGEMENT
// ═══════════════════════════════════════════════════════════════════════════

function initTheme() {
    const savedTheme = localStorage.getItem('theme') || 'dark';
    document.documentElement.setAttribute('data-theme', savedTheme);
    updateThemeIcon(savedTheme);
}

function toggleTheme() {
    const currentTheme = document.documentElement.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    document.documentElement.setAttribute('data-theme', newTheme);
    localStorage.setItem('theme', newTheme);
    updateThemeIcon(newTheme);
}

function updateThemeIcon(theme) {
    const icon = themeToggle.querySelector('i');
    icon.className = theme === 'dark' ? 'fas fa-sun' : 'fas fa-moon';
}

themeToggle.addEventListener('click', toggleTheme);

// ═══════════════════════════════════════════════════════════════════════════
// MODEL MANAGEMENT
// ═══════════════════════════════════════════════════════════════════════════

async function changeModel(modelName) {
    try {
        showLoading(true);
        addSystemMessage(`Switching to ${modelName}...`);
        
        const response = await fetch('/api/change-model', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                model_name: modelName
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            addSystemMessage(`✅ Successfully switched to ${modelName}`);
            updateApiStatus(true, 'ONLINE');
        } else {
            addSystemMessage(`❌ Failed to switch model: ${data.error}`);
        }
    } catch (error) {
        addSystemMessage(`❌ Error changing model: ${error.message}`);
    } finally {
        showLoading(false);
    }
}

function updateApiStatus(isOnline, status) {
    if (apiStatus) {
        const indicator = apiStatus.querySelector('.status-indicator');
        if (indicator) {
            if (isOnline) {
                indicator.className = 'status-indicator online';
                indicator.textContent = '🟢 ONLINE';
            } else {
                indicator.className = 'status-indicator offline';
                indicator.textContent = `🔴 ${status}`;
            }
        }
    }
}

function setupModelSelector() {
    if (modelSelect) {
        modelSelect.addEventListener('change', (e) => {
            const selectedModel = e.target.value;
            if (selectedModel) {
                changeModel(selectedModel);
            }
        });
    }
}

// ═══════════════════════════════════════════════════════════════════════════
// SESSION MANAGEMENT
// ═══════════════════════════════════════════════════════════════════════════

async function createNewSession() {
    try {
        showLoading(true);
        
        const response = await fetch('/api/new-session', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        
        if (data.success) {
            currentSessionId = data.session_id;
            maxMessages = data.max_messages;
            messageCount = 0;
            selectedFiles = [];
            
            updateSessionInfo();
            updateMessageCounter();
            
            welcomeScreen.style.display = 'none';
            chatInterface.style.display = 'block';
            chatMessages.innerHTML = '';
            imagePreview.innerHTML = '';
            uploadSection.style.display = 'block';
            
            addSystemMessage('Welcome! Upload component images to begin analysis.');
        } else {
            showError('Failed to create session: ' + data.error);
        }
    } catch (error) {
        showError('Error creating session: ' + error.message);
    } finally {
        showLoading(false);
    }
}

function updateSessionInfo() {
    if (currentSessionId) {
        sessionInfo.textContent = `Session: ${currentSessionId.substring(0, 8)}`;
    } else {
        sessionInfo.textContent = 'No active session';
    }
}

function updateMessageCounter() {
    messageCountSpan.textContent = messageCount;
    maxMessagesSpan.textContent = maxMessages;
    
    // Enable report generation after 3 messages
    if (messageCount >= 3) {
        if (generateReportBtn) {
            generateReportBtn.disabled = false;
            generateReportBtn.textContent = '📄 Generate Report';
            generateReportBtn.title = 'Generate professional engineering report';
        }
    } else {
        if (generateReportBtn) {
            generateReportBtn.disabled = true;
            generateReportBtn.textContent = `📄 Generate Report (${3 - messageCount} more messages needed)`;
            generateReportBtn.title = `Minimum 3 messages required. Current: ${messageCount}`;
        }
    }
    
    if (messageCount >= maxMessages) {
        messageInput.disabled = true;
        sendBtn.disabled = true;
        showMaxMessagesModal();
    }
}

function showMaxMessagesModal() {
    maxMessagesModal.classList.add('active');
}

function hideMaxMessagesModal() {
    maxMessagesModal.classList.remove('active');
}

// ═══════════════════════════════════════════════════════════════════════════
// FILE UPLOAD HANDLING
// ═══════════════════════════════════════════════════════════════════════════

function setupFileUpload() {
    // Click to browse - ONLY the browse button triggers file selection
    browseBtn.addEventListener('click', (e) => {
        e.preventDefault();
        e.stopPropagation();
        fileInput.click();
    });
    
    // Remove upload area click to prevent double dialog
    // Users can only click the browse button to select files
    
    // File input change
    fileInput.addEventListener('change', handleFileSelect);
    
    // Drag and drop
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.classList.add('drag-over');
    });
    
    uploadArea.addEventListener('dragleave', () => {
        uploadArea.classList.remove('drag-over');
    });
    
    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.classList.remove('drag-over');
        
        const files = Array.from(e.dataTransfer.files);
        handleFiles(files);
    });
}

function handleFileSelect(e) {
    const files = Array.from(e.target.files);
    handleFiles(files);
}

function handleFiles(files) {
    const validFiles = files.filter(file => {
        const isImage = file.type.startsWith('image/');
        const isValidSize = file.size <= 10 * 1024 * 1024; // 10MB
        return isImage && isValidSize;
    });
    
    if (validFiles.length + selectedFiles.length > 5) {
        showError('Maximum 5 images allowed');
        return;
    }
    
    selectedFiles.push(...validFiles);
    displayImagePreviews();
    
    // Auto-upload if files are selected
    if (selectedFiles.length > 0) {
        uploadImages();
    }
}

function displayImagePreviews() {
    imagePreview.innerHTML = '';
    
    selectedFiles.forEach((file, index) => {
        const reader = new FileReader();
        
        reader.onload = (e) => {
            const previewItem = document.createElement('div');
            previewItem.className = 'preview-item';
            previewItem.innerHTML = `
                <img src="${e.target.result}" alt="Preview">
                <button class="remove-btn" onclick="removeImage(${index})">
                    <i class="fas fa-times"></i>
                </button>
            `;
            imagePreview.appendChild(previewItem);
        };
        
        reader.readAsDataURL(file);
    });
}

function removeImage(index) {
    selectedFiles.splice(index, 1);
    displayImagePreviews();
}

async function uploadImages() {
    if (!currentSessionId) {
        showError('No active session. Please start a new session.');
        return;
    }
    
    if (selectedFiles.length === 0) {
        showError('Please select images to upload');
        return;
    }
    
    try {
        showLoading(true);
        
        const formData = new FormData();
        formData.append('session_id', currentSessionId);
        
        selectedFiles.forEach(file => {
            formData.append('images', file);
        });
        
        const response = await fetch('/api/upload-image', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            addMessage('user', `Uploaded ${data.images_uploaded} image(s) for analysis`);
            addMessage('assistant', data.analysis);
            
            messageCount = data.message_count;
            updateMessageCounter();
            
            if (data.suggested_questions) {
                showSuggestedQuestions(data.suggested_questions);
            }
            
            // Hide upload section after first upload
            uploadSection.style.display = 'none';
            
            // Enable chat input
            messageInput.disabled = false;
            generateReportBtn.disabled = false;
            
            // Clear selected files
            selectedFiles = [];
            imagePreview.innerHTML = '';
            fileInput.value = '';
        } else {
            showError('Upload failed: ' + data.error);
        }
    } catch (error) {
        showError('Error uploading images: ' + error.message);
    } finally {
        showLoading(false);
    }
}

// ═══════════════════════════════════════════════════════════════════════════
// CHAT FUNCTIONALITY
// ═══════════════════════════════════════════════════════════════════════════

function setupChat() {
    messageInput.addEventListener('input', () => {
        sendBtn.disabled = !messageInput.value.trim();
        autoResizeTextarea();
    });
    
    messageInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
    
    sendBtn.addEventListener('click', sendMessage);
}

function autoResizeTextarea() {
    messageInput.style.height = 'auto';
    messageInput.style.height = messageInput.scrollHeight + 'px';
}

async function sendMessage() {
    const message = messageInput.value.trim();
    
    if (!message || !currentSessionId) return;
    
    try {
        // Add user message to UI
        addMessage('user', message);
        messageInput.value = '';
        messageInput.style.height = 'auto';
        sendBtn.disabled = true;
        
        showLoading(true);
        hideSuggestedQuestions();
        
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: currentSessionId,
                message: message
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            addMessage('assistant', data.response);
            
            messageCount = data.message_count;
            updateMessageCounter();
            
            if (data.suggested_questions) {
                showSuggestedQuestions(data.suggested_questions);
            }
        } else {
            if (data.max_reached) {
                showMaxMessagesModal();
            } else if (data.error_type === 'quota_exceeded') {
                // Handle quota exceeded errors specially
                addSystemMessage(`⚠️ ${data.error}`);
                if (data.suggested_action === 'switch_model') {
                    addSystemMessage('💡 Tip: Use the "AI Model" dropdown in the header to switch to Gemini 1.5 Flash (Free)');
                }
            } else {
                showError('Chat error: ' + data.error);
            }
        }
    } catch (error) {
        showError('Error sending message: ' + error.message);
    } finally {
        showLoading(false);
    }
}

function addMessage(role, content) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;
    
    const timestamp = new Date().toLocaleTimeString();
    const roleLabel = role === 'user' ? 'You' : 'Assistant';
    const roleIcon = role === 'user' ? '<i class="fas fa-user"></i>' : '<i class="fas fa-robot"></i>';
    
    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    
    messageDiv.innerHTML = `
        <div class="message-header">
            <span class="role">${roleIcon} ${roleLabel}</span>
            <span class="timestamp">${timestamp}</span>
        </div>
    `;
    
    messageDiv.appendChild(messageContent);
    chatMessages.appendChild(messageDiv);
    
    // If it's an AI message, use typing effect
    if (role === 'assistant') {
        typeMessage(messageContent, content);
    } else {
        messageContent.innerHTML = content;
    }
    
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function typeMessage(element, text, speed = 50) {
    // Convert markdown to HTML first
    const htmlContent = convertMarkdownToHtml(text);
    
    // Split into lines for line-by-line streaming
    const lines = htmlContent.split('<br>');
    element.innerHTML = '';
    
    let currentLineIndex = 0;
    
    function addNextLine() {
        if (currentLineIndex < lines.length) {
            const line = lines[currentLineIndex];
            
            // Create a div for this line
            const lineDiv = document.createElement('div');
            lineDiv.innerHTML = line;
            lineDiv.style.opacity = '0';
            lineDiv.style.animation = 'fadeInText 0.5s ease-in-out forwards';
            
            element.appendChild(lineDiv);
            
            // Scroll to bottom
            chatMessages.scrollTop = chatMessages.scrollHeight;
            
            currentLineIndex++;
            setTimeout(addNextLine, speed);
        }
    }
    
    addNextLine();
}

function convertMarkdownToHtml(text) {
    let html = text;
    
    // First, handle line breaks properly
    html = html.replace(/\n\n/g, '</p><p>'); // Double line breaks = new paragraph
    html = html.replace(/\n/g, '<br>'); // Single line breaks = <br>
    
    // Convert **bold** to <strong>
    html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    
    // Convert bullet points (remove * and make proper list items)
    html = html.replace(/^\* (.*?)(<br>|$)/gm, '<li>$1</li>');
    
    // Wrap consecutive <li> items in <ul> and remove extra <br> tags
    html = html.replace(/(<li>.*?<\/li>)+/g, function(match) {
        return '<ul>' + match + '</ul>';
    });
    
    // Clean up extra <br> tags around lists
    html = html.replace(/<br>\s*<ul>/g, '<ul>');
    html = html.replace(/<\/ul>\s*<br>/g, '</ul>');
    
    // Wrap in paragraphs if not already wrapped
    if (!html.startsWith('<p>') && !html.startsWith('<ul>')) {
        html = '<p>' + html + '</p>';
    }
    
    return html;
}

function addSystemMessage(content) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message assistant';
    
    messageDiv.innerHTML = `
        <div class="message-header">
            <div class="message-avatar">
                <i class="fas fa-info-circle"></i>
            </div>
            <span class="message-role">System</span>
        </div>
        <div class="message-content">${content}</div>
    `;
    
    chatMessages.appendChild(messageDiv);
}

function formatMessage(content) {
    // Basic formatting: preserve line breaks and add some styling
    return content
        .replace(/\n/g, '<br>')
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\*(.*?)\*/g, '<em>$1</em>');
}

// ═══════════════════════════════════════════════════════════════════════════
// SUGGESTED QUESTIONS
// ═══════════════════════════════════════════════════════════════════════════

function showSuggestedQuestions(questions) {
    suggestionsContainer.innerHTML = '';
    
    questions.forEach(question => {
        const chip = document.createElement('div');
        chip.className = 'suggestion-chip';
        chip.textContent = question;
        chip.addEventListener('click', () => {
            messageInput.value = question;
            sendBtn.disabled = false;
            hideSuggestedQuestions();
        });
        suggestionsContainer.appendChild(chip);
    });
    
    suggestedQuestions.style.display = 'block';
}

function hideSuggestedQuestions() {
    suggestedQuestions.style.display = 'none';
}

// ═══════════════════════════════════════════════════════════════════════════
// REPORT GENERATION
// ═══════════════════════════════════════════════════════════════════════════

async function generateReport() {
    if (!currentSessionId) {
        showError('No active session');
        return;
    }
    
    try {
        showLoading(true);
        addSystemMessage('Generating professional engineering report...');
        
        const response = await fetch('/api/generate-report', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: currentSessionId
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            addSystemMessage(`✅ Advanced Professional Engineering Report Generated!`);
            addSystemMessage(`🔬 **AI-Powered Analysis Complete**: Dynamic report created based on conversation context and technical content.`);
            addSystemMessage(`📋 **Report Features**: Executive Summary, Component Analysis, Design Methodology, Safety Guidelines, Quality Review, and Professional Recommendations.`);
            addSystemMessage(`🏆 **Professional Standards**: IEEE compliance, industry best practices, and engineering documentation standards.`);
            addSystemMessage(`<a href="/api/download-report/${data.filename}" download style="color: var(--accent-primary); text-decoration: underline; font-weight: bold;">📥 Download Professional Engineering Report</a>`);
            
            // Auto-download
            window.location.href = `/api/download-report/${data.filename}`;
        } else {
            if (data.min_messages_required) {
                addSystemMessage(`⚠️ ${data.error}`);
                addSystemMessage(`💡 Continue the conversation to reach the minimum requirement, then try generating the report again.`);
            } else {
                showError('Report generation failed: ' + data.error);
            }
        }
    } catch (error) {
        showError('Error generating report: ' + error.message);
    } finally {
        showLoading(false);
    }
}

generateReportBtn.addEventListener('click', generateReport);

// ═══════════════════════════════════════════════════════════════════════════
// UI HELPERS
// ═══════════════════════════════════════════════════════════════════════════

function showLoading(show) {
    loadingAnimation.style.display = show ? 'block' : 'none';
}

function showError(message) {
    addSystemMessage(`⚠️ Error: ${message}`);
}

// ═══════════════════════════════════════════════════════════════════════════
// EVENT LISTENERS
// ═══════════════════════════════════════════════════════════════════════════

startBtn.addEventListener('click', createNewSession);
newSessionBtn.addEventListener('click', createNewSession);
modalNewSessionBtn.addEventListener('click', () => {
    hideMaxMessagesModal();
    createNewSession();
});

// Close modal on background click
maxMessagesModal.addEventListener('click', (e) => {
    if (e.target === maxMessagesModal) {
        hideMaxMessagesModal();
    }
});

// ═══════════════════════════════════════════════════════════════════════════
// INITIALIZATION
// ═══════════════════════════════════════════════════════════════════════════

function init() {
    initTheme();
    setupFileUpload();
    setupChat();
    setupModelSelector();
    
    console.log('Aymen\'s Electrical Assistant - Powered by Aymen\'s Labs - Professional Engineering System initialized');
}

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}
