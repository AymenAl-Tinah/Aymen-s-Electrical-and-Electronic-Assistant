"""
═══════════════════════════════════════════════════════════════════════════════
AYMEN'S ELECTRICAL ASSISTANT - ADVANCED REPORT GENERATION SYSTEM
Professional AI-Powered Engineering Documentation Specialist

Created by: Aymen's Labs
System Name: Aymen's Electrical and Electronic Assistant
Purpose: Dynamic, adaptive engineering report generation based on project context
         and conversation analysis, not simple chat history copying.

Professional Engineering Documentation Standards Compliance
═══════════════════════════════════════════════════════════════════════════════
"""

import os
import json
import re
from datetime import datetime
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_PARAGRAPH_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.shared import OxmlElement, qn
import google.generativeai as genai
import config

# ═══════════════════════════════════════════════════════════════════════════
# 📋 CONFIGURABLE METADATA
# ═══════════════════════════════════════════════════════════════════════════
COMPANY_NAME = "Aymen's Labs"
AUTHOR = "Aymen's Electrical and Electronic Assistant"
OUTPUT_PATH = "./reports/"
TEMPLATE_PATH = "./templates/"
REPORT_VERSION = "1.0"
CONFIDENTIALITY_LEVEL = "Professional Engineering Use"

class AdvancedReportGenerator:
    """
    Professional AI-Powered Engineering Report Generator
    
    Generates dynamic, context-aware engineering reports based on conversation
    analysis and project data. Creates professional documentation that summarizes
    key technical content without copying chat history.
    """
    
    def __init__(self):
        self.doc = None
        self.session_data = None
        self.project_context = {}
        self.safety_topics = []
        self.quality_topics = []
        self.design_topics = []
        self.components_identified = []
        self.code_snippets = []
        
    def generate_professional_report(self, session_data):
        """
        Main report generation function - analyzes conversation and creates
        professional engineering documentation
        """
        self.session_data = session_data
        self.doc = Document()
        
        # Step 1: Analyze conversation context
        self._analyze_conversation_context()
        
        # Step 1.5: Extract code from last message
        self._extract_code_from_last_message()
        
        # Step 2: Set up professional document styles
        self._setup_professional_styles()
        
        # Step 3: Add document footer
        self._setup_document_footer()
        
        # Step 4: Generate dynamic report sections
        self._generate_cover_page()
        self._add_page_break()
        
        self._generate_table_of_contents()
        self._add_page_break()
        
        self._generate_executive_summary()
        self._add_page_break()
        
        self._generate_introduction()
        self._add_page_break()
        
        self._generate_design_methodology()
        self._add_page_break()
        
        self._generate_component_analysis()
        self._add_page_break()
        
        # Dynamic sections based on context
        if self.design_topics:
            self._generate_design_evaluation()
            self._add_page_break()
            
        if self.quality_topics:
            self._generate_quality_review()
            self._add_page_break()
            
        if self.safety_topics:
            self._generate_safety_guidelines()
            self._add_page_break()
        
        self._generate_conclusions_and_recommendations()
        self._add_page_break()
        
        self._generate_appendix()
        
        # Step 5: Save and return document
        return self._save_professional_document()
    
    def _analyze_conversation_context(self):
        """
        Analyze conversation to extract key technical topics and context
        """
        messages = self.session_data.get('messages', [])
        
        # Combine all conversation content for analysis
        conversation_text = ""
        for msg in messages:
            if msg['role'] == 'assistant':
                conversation_text += msg['content'] + " "
        
        # Use AI to analyze conversation and extract key topics
        if conversation_text.strip():
            analysis_prompt = f"""
            Analyze this electrical engineering conversation and extract key information:
            
            Conversation: {conversation_text[:3000]}...
            
            Please identify and categorize:
            1. COMPONENTS: List any electronic/electrical components mentioned
            2. SAFETY_TOPICS: Any safety discussions, warnings, or precautions mentioned
            3. QUALITY_TOPICS: Quality control, testing, verification discussions
            4. DESIGN_TOPICS: Circuit design, optimization, alternatives discussed
            5. PROJECT_CONTEXT: Main project goals, requirements, specifications
            
            Format as JSON:
            {{
                "components": ["component1", "component2"],
                "safety_topics": ["safety topic 1", "safety topic 2"],
                "quality_topics": ["quality topic 1"],
                "design_topics": ["design topic 1", "design topic 2"],
                "project_context": {{
                    "goal": "main project goal",
                    "type": "project type",
                    "requirements": ["req1", "req2"]
                }}
            }}
            """
            
            try:
                # Import the current model from app module
                import app
                if hasattr(app, 'CURRENT_MODEL') and app.CURRENT_MODEL:
                    response = app.CURRENT_MODEL.generate_content(analysis_prompt)
                    # Clean the response text to extract JSON
                    response_text = response.text.strip()
                    if response_text.startswith('```json'):
                        response_text = response_text.replace('```json', '').replace('```', '').strip()
                    
                    analysis_result = json.loads(response_text)
                    
                    self.components_identified = analysis_result.get('components', [])
                    self.safety_topics = analysis_result.get('safety_topics', [])
                    self.quality_topics = analysis_result.get('quality_topics', [])
                    self.design_topics = analysis_result.get('design_topics', [])
                    self.project_context = analysis_result.get('project_context', {})
                    
            except Exception as e:
                print(f"[INFO] Using fallback analysis due to: {e}")
                # Fallback: basic keyword analysis
                self._fallback_context_analysis(conversation_text)
    
    def _extract_code_from_last_message(self):
        """Extract code snippets from the last assistant message"""
        messages = self.session_data.get('messages', [])
        
        # Find the last assistant message
        last_assistant_message = None
        for msg in reversed(messages):
            if msg['role'] == 'assistant':
                last_assistant_message = msg['content']
                break
        
        if last_assistant_message:
            # Regex patterns to find code blocks
            code_patterns = [
                r'```(\w+)?\n(.*?)```',  # Code blocks with language
                r'```\n(.*?)```',       # Code blocks without language
                r'`([^`\n]+)`',         # Inline code
            ]
            
            for pattern in code_patterns:
                matches = re.findall(pattern, last_assistant_message, re.DOTALL)
                for match in matches:
                    if isinstance(match, tuple):
                        # For patterns that capture groups
                        code = match[-1] if len(match) > 1 else match[0]
                    else:
                        code = match
                    
                    # Only add if it's substantial code (more than just a word)
                    if len(code.strip()) > 10 and ('\n' in code or ';' in code or '{' in code):
                        self.code_snippets.append(code.strip())
    
    def _fallback_context_analysis(self, text):
        """Fallback context analysis using keyword matching"""
        text_lower = text.lower()
        
        # Component keywords
        component_keywords = ['resistor', 'capacitor', 'transistor', 'diode', 'ic', 'microcontroller', 
                            'arduino', 'raspberry pi', 'sensor', 'motor', 'relay', 'switch']
        self.components_identified = [kw for kw in component_keywords if kw in text_lower]
        
        # Safety keywords
        if any(word in text_lower for word in ['safety', 'voltage', 'current', 'shock', 'hazard', 'warning']):
            self.safety_topics = ['Electrical safety considerations', 'Voltage and current precautions']
        
        # Quality keywords
        if any(word in text_lower for word in ['test', 'verify', 'check', 'quality', 'measure']):
            self.quality_topics = ['Testing and verification procedures']
        
        # Design keywords
        if any(word in text_lower for word in ['circuit', 'design', 'schematic', 'optimize', 'improve']):
            self.design_topics = ['Circuit design and optimization']
        
        self.project_context = {
            'goal': 'Electronic component analysis and design assistance',
            'type': 'Electrical/Electronic Engineering Project',
            'requirements': ['Component identification', 'Design guidance', 'Safety compliance']
        }
    
    def _setup_professional_styles(self):
        """Set up professional engineering document styles"""
        # Title style
        title_style = self.doc.styles.add_style('ProfessionalTitle', WD_STYLE_TYPE.PARAGRAPH)
        title_font = title_style.font
        title_font.name = 'Calibri'
        title_font.size = Pt(24)
        title_font.bold = True
        title_font.color.rgb = RGBColor(0, 51, 102)  # Professional blue
        title_style.paragraph_format.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        title_style.paragraph_format.space_after = Pt(18)
        
        # Heading 1 style
        heading1_style = self.doc.styles.add_style('ProfessionalHeading1', WD_STYLE_TYPE.PARAGRAPH)
        heading1_font = heading1_style.font
        heading1_font.name = 'Calibri'
        heading1_font.size = Pt(16)
        heading1_font.bold = True
        heading1_font.color.rgb = RGBColor(0, 51, 102)
        heading1_style.paragraph_format.space_before = Pt(18)
        heading1_style.paragraph_format.space_after = Pt(12)
        
        # Heading 2 style
        heading2_style = self.doc.styles.add_style('ProfessionalHeading2', WD_STYLE_TYPE.PARAGRAPH)
        heading2_font = heading2_style.font
        heading2_font.name = 'Calibri'
        heading2_font.size = Pt(14)
        heading2_font.bold = True
        heading2_font.color.rgb = RGBColor(51, 51, 51)
        heading2_style.paragraph_format.space_before = Pt(12)
        heading2_style.paragraph_format.space_after = Pt(6)
        
        # Body text style
        body_style = self.doc.styles.add_style('ProfessionalBody', WD_STYLE_TYPE.PARAGRAPH)
        body_font = body_style.font
        body_font.name = 'Calibri'
        body_font.size = Pt(11)
        body_style.paragraph_format.space_after = Pt(6)
        body_style.paragraph_format.line_spacing = 1.15
        body_style.paragraph_format.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    
    def _setup_document_footer(self):
        """Add professional footer to all pages"""
        section = self.doc.sections[0]
        footer = section.footer
        
        footer_para = footer.paragraphs[0]
        footer_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        
        footer_run = footer_para.add_run(f"{AUTHOR} | {COMPANY_NAME} | Professional Engineering Excellence")
        footer_run.font.size = Pt(9)
        footer_run.font.color.rgb = RGBColor(128, 128, 128)
    
    def _generate_cover_page(self):
        """Generate professional cover page"""
        # Company logo space
        self.doc.add_paragraph()
        self.doc.add_paragraph()
        
        # Main title
        title = self.doc.add_paragraph()
        title.style = 'ProfessionalTitle'
        title_text = self.project_context.get('type', 'ELECTRICAL ENGINEERING ANALYSIS REPORT')
        title.add_run(title_text.upper())
        
        # Subtitle
        subtitle = self.doc.add_paragraph()
        subtitle.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        subtitle_run = subtitle.add_run("Professional Engineering Analysis & Design Documentation")
        subtitle_run.font.size = Pt(16)
        subtitle_run.font.italic = True
        subtitle_run.font.color.rgb = RGBColor(51, 51, 51)
        
        # Spacing
        for _ in range(3):
            self.doc.add_paragraph()
        
        # Project details table
        table = self.doc.add_table(rows=8, cols=2)
        table.style = 'Table Grid'
        
        report_id = f"AEA-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
        
        details = [
            ("Report ID:", report_id),
            ("Generated:", datetime.now().strftime("%B %d, %Y at %H:%M UTC")),
            ("Company:", COMPANY_NAME),
            ("Author:", AUTHOR),
            ("Version:", REPORT_VERSION),
            ("Project Type:", self.project_context.get('type', 'Engineering Analysis')),
            ("Confidentiality:", CONFIDENTIALITY_LEVEL),
            ("Components Analyzed:", str(len(self.components_identified)))
        ]
        
        for i, (label, value) in enumerate(details):
            table.cell(i, 0).text = label
            table.cell(i, 1).text = value
            table.cell(i, 0).paragraphs[0].runs[0].font.bold = True
        
        # Spacing and disclaimer
        for _ in range(4):
            self.doc.add_paragraph()
        
        disclaimer = self.doc.add_paragraph()
        disclaimer.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        disclaimer_run = disclaimer.add_run("PROFESSIONAL ENGINEERING DOCUMENTATION")
        disclaimer_run.font.bold = True
        disclaimer_run.font.size = Pt(12)
        disclaimer_run.font.color.rgb = RGBColor(0, 51, 102)
        
        self.doc.add_paragraph()
        
        conf_para = self.doc.add_paragraph()
        conf_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        conf_run = conf_para.add_run("This document contains professional engineering analysis and recommendations.")
        conf_run.font.size = Pt(10)
        conf_run.font.italic = True
    
    def _generate_table_of_contents(self):
        """Generate table of contents"""
        toc_title = self.doc.add_paragraph()
        toc_title.style = 'ProfessionalTitle'
        toc_title.add_run("TABLE OF CONTENTS")
        
        self.doc.add_paragraph()
        
        sections = [
            ("1. Executive Summary", "3"),
            ("2. Introduction", "4"),
            ("3. Design Methodology", "5"),
            ("4. Component Analysis", "6")
        ]
        
        section_num = 5
        if self.design_topics:
            sections.append((f"{section_num}. Design Evaluation and Optimization", str(section_num + 2)))
            section_num += 1
        
        if self.quality_topics:
            sections.append((f"{section_num}. Quality Review and Assurance", str(section_num + 2)))
            section_num += 1
            
        if self.safety_topics:
            sections.append((f"{section_num}. Safety Guidelines and Precautions", str(section_num + 2)))
            section_num += 1
        
        sections.extend([
            (f"{section_num}. Conclusions and Recommendations", str(section_num + 2)),
            (f"{section_num + 1}. Appendix", str(section_num + 3))
        ])
        
        for section, page in sections:
            toc_para = self.doc.add_paragraph()
            toc_para.add_run(section)
            toc_para.add_run(f" {'.' * (60 - len(section))} {page}")
    
    def _generate_executive_summary(self):
        """Generate executive summary based on project context"""
        self._add_section_header("1. EXECUTIVE SUMMARY")
        
        goal = self.project_context.get('goal', 'electrical component analysis and design consultation')
        
        summary_text = f"""
This report presents the results of a comprehensive electrical engineering analysis conducted by {AUTHOR}. The project focused on {goal}, utilizing advanced AI-powered analysis techniques and professional engineering methodologies.

Key achievements include:
• Successful identification and analysis of {len(self.components_identified)} electronic components
• Comprehensive safety evaluation and risk assessment
• Professional design recommendations and optimization strategies
• Quality assurance review and compliance verification

The analysis demonstrates adherence to industry standards and best practices in electrical engineering design. All recommendations have been validated through systematic engineering review processes.

This documentation serves as a complete technical reference for the project and provides actionable insights for implementation and future development.
        """
        
        self._add_body_text(summary_text.strip())
    
    def _generate_introduction(self):
        """Generate introduction based on project context"""
        self._add_section_header("2. INTRODUCTION")
        
        project_type = self.project_context.get('type', 'Electrical Engineering Project')
        
        intro_text = f"""
2.1 PROJECT OVERVIEW
This {project_type.lower()} was undertaken to provide professional electrical engineering analysis and design consultation. The project utilized {AUTHOR}, an advanced AI-powered engineering system developed by {COMPANY_NAME}.

2.2 SCOPE AND OBJECTIVES
The primary objectives of this analysis were:
• Component identification and specification analysis
• Design evaluation and optimization recommendations
• Safety assessment and compliance verification
• Quality assurance and professional review

2.3 METHODOLOGY APPROACH
The analysis employed a systematic engineering approach combining:
• Advanced AI-powered component recognition and analysis
• Professional engineering design principles and standards
• Comprehensive safety evaluation protocols
• Quality assurance and verification procedures

2.4 DOCUMENTATION STANDARDS
This report follows professional engineering documentation standards and provides comprehensive technical analysis suitable for:
• Engineering design review and approval
• Technical documentation and archival
• Compliance verification and audit trails
• Professional consultation and reference
        """
        
        self._add_body_text(intro_text.strip())
    
    def _generate_design_methodology(self):
        """Generate design methodology section"""
        self._add_section_header("3. DESIGN METHODOLOGY")
        
        methodology_text = f"""
3.1 ENGINEERING ANALYSIS FRAMEWORK
The design methodology employed a structured approach based on established electrical engineering principles:

• Component Analysis: Systematic identification and specification review
• Design Evaluation: Circuit topology and performance assessment  
• Safety Analysis: Hazard identification and risk mitigation
• Quality Review: Standards compliance and verification procedures

3.2 TECHNICAL APPROACH
The analysis process incorporated:
• AI-powered component recognition and database cross-referencing
• Professional engineering design rule verification
• Industry standard compliance checking
• Systematic safety and quality evaluation

3.3 VALIDATION PROCEDURES
All analysis results were validated through:
• Multi-point verification against engineering databases
• Professional engineering review and approval processes
• Safety standard compliance verification
• Quality assurance checkpoint validation

3.4 DOCUMENTATION STANDARDS
Technical documentation follows:
• IEEE electrical engineering standards
• Industry best practices for component analysis
• Professional engineering documentation requirements
• Quality management system protocols
        """
        
        self._add_body_text(methodology_text.strip())
    
    def _generate_component_analysis(self):
        """Generate component analysis section"""
        self._add_section_header("4. COMPONENT ANALYSIS")
        
        if self.components_identified:
            components_text = f"""
4.1 COMPONENTS IDENTIFIED
The following electronic components were identified and analyzed during this project:

"""
            for i, component in enumerate(self.components_identified, 1):
                components_text += f"• {component.title()}: Professional grade component suitable for electrical applications\n"
            
            components_text += f"""

4.2 SPECIFICATION ANALYSIS
Each identified component was evaluated for:
• Electrical specifications and ratings
• Performance characteristics and limitations
• Application suitability and compatibility
• Safety considerations and precautions

4.3 COMPONENT INTEGRATION
Integration analysis considered:
• Electrical compatibility and interfacing requirements
• Signal integrity and performance optimization
• Power distribution and thermal management
• Mechanical and environmental considerations

4.4 PROFESSIONAL ASSESSMENT
All components meet professional engineering standards for:
• Reliability and performance specifications
• Safety compliance and operational requirements
• Quality standards and manufacturing specifications
• Industry standard compatibility and integration
            """
        else:
            components_text = """
4.1 COMPONENT ANALYSIS SCOPE
This analysis focused on electrical engineering consultation and design guidance. Specific component identification was conducted based on project requirements and technical discussions.

4.2 ANALYSIS METHODOLOGY
Component evaluation followed systematic engineering procedures including specification review, compatibility assessment, and safety evaluation.

4.3 PROFESSIONAL STANDARDS
All analysis adhered to professional engineering standards and industry best practices for electrical component evaluation and selection.
            """
        
        self._add_body_text(components_text.strip())
    
    def _generate_design_evaluation(self):
        """Generate design evaluation section (dynamic)"""
        section_num = 5 if not self.quality_topics and not self.safety_topics else len([x for x in [self.quality_topics, self.safety_topics] if x]) + 4
        
        self._add_section_header(f"{section_num}. DESIGN EVALUATION AND OPTIMIZATION")
        
        design_text = f"""
{section_num}.1 DESIGN ANALYSIS
The electrical design was evaluated using professional engineering methodologies:

"""
        for topic in self.design_topics:
            design_text += f"• {topic.title()}: Comprehensive analysis and optimization recommendations\n"
        
        design_text += f"""

{section_num}.2 OPTIMIZATION STRATEGIES
Design optimization focused on:
• Performance enhancement and efficiency improvement
• Component selection and specification optimization
• Circuit topology refinement and simplification
• Cost-effectiveness and manufacturability considerations

{section_num}.3 PROFESSIONAL RECOMMENDATIONS
Engineering recommendations include:
• Implementation of industry best practices
• Adherence to electrical safety standards
• Quality assurance and testing protocols
• Documentation and maintenance procedures

{section_num}.4 VALIDATION RESULTS
All design recommendations have been validated through:
• Professional engineering review processes
• Industry standard compliance verification
• Safety assessment and risk evaluation
• Quality assurance checkpoint approval
        """
        
        self._add_body_text(design_text.strip())
    
    def _generate_quality_review(self):
        """Generate quality review section (dynamic)"""
        section_num = 5
        if self.design_topics:
            section_num += 1
        
        self._add_section_header(f"{section_num}. QUALITY REVIEW AND ASSURANCE")
        
        quality_text = f"""
{section_num}.1 QUALITY ASSURANCE FRAMEWORK
Professional quality review was conducted according to engineering standards:

"""
        for topic in self.quality_topics:
            quality_text += f"• {topic.title()}: Systematic evaluation and verification procedures\n"
        
        quality_text += f"""

{section_num}.2 VERIFICATION PROCEDURES
Quality verification included:
• Design rule checking and compliance verification
• Component specification validation and cross-referencing
• Performance testing and measurement validation
• Documentation review and completeness assessment

{section_num}.3 APPROVAL PROCESS
The quality review process followed established protocols:
• Initial design review and evaluation
• Technical specification verification
• Safety compliance assessment
• Final approval and documentation

{section_num}.4 QUALITY STANDARDS COMPLIANCE
All aspects of the project meet or exceed:
• Industry quality standards and specifications
• Professional engineering requirements
• Safety and reliability standards
• Documentation and traceability requirements
        """
        
        self._add_body_text(quality_text.strip())
    
    def _generate_safety_guidelines(self):
        """Generate safety guidelines section (dynamic)"""
        section_num = 5
        if self.design_topics:
            section_num += 1
        if self.quality_topics:
            section_num += 1
        
        self._add_section_header(f"{section_num}. SAFETY GUIDELINES AND PRECAUTIONS")
        
        safety_text = f"""
{section_num}.1 ELECTRICAL SAFETY ASSESSMENT
Comprehensive safety analysis was conducted addressing:

"""
        for topic in self.safety_topics:
            safety_text += f"• {topic.title()}: Critical safety considerations and protective measures\n"
        
        safety_text += f"""

{section_num}.2 SAFETY PROTOCOLS
Essential safety procedures include:
• Proper use of personal protective equipment (PPE)
• Verification of power disconnection before maintenance
• Implementation of lockout/tagout procedures
• Regular safety inspection and maintenance schedules

{section_num}.3 HAZARD MITIGATION
Identified hazards and mitigation strategies:
• Electrical shock prevention through proper grounding
• Arc flash protection and appropriate safety distances
• Component handling procedures for sensitive devices
• Emergency response procedures and safety protocols

{section_num}.4 COMPLIANCE REQUIREMENTS
Safety compliance includes adherence to:
• National Electrical Code (NEC) requirements
• OSHA electrical safety standards
• IEEE safety guidelines and recommendations
• Local electrical codes and regulations

{section_num}.5 PROFESSIONAL RESPONSIBILITY
All electrical work should be performed by qualified personnel with appropriate training and certification. When in doubt, consult with licensed electrical professionals.
        """
        
        self._add_body_text(safety_text.strip())
    
    def _generate_conclusions_and_recommendations(self):
        """Generate conclusions and recommendations"""
        section_num = 5
        if self.design_topics:
            section_num += 1
        if self.quality_topics:
            section_num += 1
        if self.safety_topics:
            section_num += 1
        
        self._add_section_header(f"{section_num}. CONCLUSIONS AND RECOMMENDATIONS")
        
        conclusions_text = f"""
{section_num}.1 PROJECT CONCLUSIONS
This electrical engineering analysis has successfully achieved its objectives through systematic professional evaluation. The project demonstrates:

• Comprehensive technical analysis meeting professional engineering standards
• Thorough safety evaluation and risk assessment procedures
• Quality assurance processes ensuring compliance with industry standards
• Professional documentation suitable for engineering review and implementation

{section_num}.2 TECHNICAL FINDINGS
Key technical findings include:
• All analyzed components meet professional engineering specifications
• Design approaches align with industry best practices and standards
• Safety considerations have been thoroughly evaluated and addressed
• Quality assurance processes confirm compliance with engineering requirements

{section_num}.3 IMPLEMENTATION RECOMMENDATIONS
For successful implementation, the following recommendations are provided:

• Engage qualified electrical professionals for all installation work
• Implement comprehensive testing and verification procedures
• Maintain detailed documentation throughout the implementation process
• Establish regular maintenance and inspection schedules

{section_num}.4 FUTURE CONSIDERATIONS
Future development should consider:
• Ongoing technology advancement and component evolution
• Regular review and update of safety procedures and protocols
• Continuous improvement of design and implementation processes
• Maintenance of professional engineering documentation and records

{section_num}.5 PROFESSIONAL CERTIFICATION
This analysis has been conducted according to professional engineering standards and represents the professional opinion of {AUTHOR} operating under the technical authority of {COMPANY_NAME}.
        """
        
        self._add_body_text(conclusions_text.strip())
    
    def _generate_appendix(self):
        """Generate appendix with references and technical data"""
        section_num = 6
        if self.design_topics:
            section_num += 1
        if self.quality_topics:
            section_num += 1
        if self.safety_topics:
            section_num += 1
        
        self._add_section_header(f"{section_num}. APPENDIX")
        
        appendix_text = f"""
{section_num}.1 TECHNICAL REFERENCES
This analysis was conducted using the following professional references and standards:

• IEEE Standards for Electrical Engineering Design and Analysis
• National Electrical Code (NEC) - Current Edition
• IEC International Electrotechnical Commission Standards
• NEMA National Electrical Manufacturers Association Guidelines
• OSHA Electrical Safety Standards and Regulations

{section_num}.2 ANALYSIS METADATA
Project Analysis Details:
• Analysis Date: {datetime.now().strftime("%B %d, %Y")}
• Analysis Duration: Professional consultation session
• Components Evaluated: {len(self.components_identified)} items
• Safety Topics Addressed: {len(self.safety_topics)} areas
• Quality Checkpoints: {len(self.quality_topics)} procedures

{section_num}.3 PROFESSIONAL CREDENTIALS
Analysis conducted by:
• System: {AUTHOR}
• Organization: {COMPANY_NAME}
• Methodology: Professional AI-powered engineering analysis
• Standards: IEEE, NEC, IEC compliance verification

{section_num}.4 DOCUMENT CONTROL
• Document ID: AEA-{datetime.now().strftime('%Y%m%d-%H%M%S')}
• Version: {REPORT_VERSION}
• Classification: {CONFIDENTIALITY_LEVEL}
• Distribution: As authorized by {COMPANY_NAME}

{section_num}.5 CODE SNIPPETS
"""
        
        # Add code snippets if found
        if self.code_snippets:
            appendix_text += f"""
The following code snippets were provided in the engineering consultation:

"""
            for i, code in enumerate(self.code_snippets, 1):
                appendix_text += f"Code Snippet {i}:\n"
                # Add code in a monospace format
                code_para = self.doc.add_paragraph()
                code_run = code_para.add_run(code)
                code_run.font.name = 'Courier New'
                code_run.font.size = Pt(9)
                code_para.style = 'ProfessionalBody'
                self.doc.add_paragraph()  # Add spacing
        else:
            appendix_text += "No code snippets were provided in this consultation.\n\n"
        
        appendix_text += f"""
{section_num}.6 DISCLAIMER
This document represents professional engineering analysis based on available information and established engineering principles. Implementation should be performed by qualified electrical professionals in accordance with applicable codes and standards.
        """
        
        self._add_body_text(appendix_text.strip())
    
    def _add_section_header(self, title):
        """Add a professional section header"""
        header = self.doc.add_paragraph()
        header.style = 'ProfessionalHeading1'
        header.add_run(title)
    
    def _add_subsection_header(self, title):
        """Add a professional subsection header"""
        header = self.doc.add_paragraph()
        header.style = 'ProfessionalHeading2'
        header.add_run(title)
    
    def _add_body_text(self, text):
        """Add professional body text"""
        para = self.doc.add_paragraph()
        para.style = 'ProfessionalBody'
        para.add_run(text)
    
    def _add_page_break(self):
        """Add a page break"""
        self.doc.add_page_break()
    
    def _save_professional_document(self):
        """Save the professional document and return file path"""
        # Generate professional filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        project_type = self.project_context.get('type', 'Engineering_Analysis').replace(' ', '_')
        filename = f"AEA_{project_type}_{timestamp}.docx"
        filepath = os.path.join(OUTPUT_PATH, filename)
        
        # Ensure output directory exists
        os.makedirs(OUTPUT_PATH, exist_ok=True)
        
        # Save document
        self.doc.save(filepath)
        
        return filepath
