"""
Advanced AI Career Bot v3.0 - FIXED & ENHANCED
Multi-Source Training, OpenRouter Integration, PyTorch 2.6+ Compatible
"""

import streamlit as st
import sys
import os
from pathlib import Path
import traceback

# Add utils to path
sys.path.append(str(Path(__file__).parent))

from utils.model_loader import (
    load_model, get_career_recommendations, check_model_files,
    get_cached_model, get_model_info, get_all_careers
)
from utils.resource_finder import get_learning_resources, get_salary_info
from utils.openrouter_agent import OpenRouterAgent
from utils.roadmap_fetcher import fetch_career_roadmap
from utils.books_recommender import recommend_books
import json

# Page configuration
st.set_page_config(
    page_title="Advanced AI Career Bot",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        font-size: 1.2rem;
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .career-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .confidence-badge {
        background: rgba(255,255,255,0.2);
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
        margin-top: 0.5rem;
    }
    .resource-box {
        background: #f8f9fa;
        border-left: 4px solid #667eea;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 5px;
    }
    .stButton>button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-weight: bold;
        font-size: 1.1rem;
        cursor: pointer;
        transition: all 0.3s;
        width: 100%;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(102,126,234,0.3);
    }
    .book-card {
        background: white;
        border: 1px solid #e0e0e0;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        transition: all 0.3s;
    }
    .book-card:hover {
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        transform: translateY(-2px);
    }
    .status-badge {
        padding: 0.25rem 0.75rem;
        border-radius: 15px;
        font-size: 0.9rem;
        font-weight: bold;
        display: inline-block;
    }
    .status-success {
        background: #d4edda;
        color: #155724;
    }
    .status-error {
        background: #f8d7da;
        color: #721c24;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'model_loaded' not in st.session_state:
    st.session_state.model_loaded = False
if 'model_load_attempted' not in st.session_state:
    st.session_state.model_load_attempted = False
if 'recommendations' not in st.session_state:
    st.session_state.recommendations = None
if 'openrouter_agent' not in st.session_state:
    st.session_state.openrouter_agent = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

def check_setup():
    """Check if the application is properly set up"""
    files_ok, missing_files = check_model_files()
    
    if not files_ok:
        st.error("❌ Model files are missing!")
        st.markdown("### Required files not found:")
        for file in missing_files:
            st.markdown(f"- ❌ {file}")
        
        st.markdown("""
        ### 📥 Setup Instructions:
        
        1. **Train your model** using the Google Colab notebook:
           - Upload `Enhanced_Training_Google_Drive.ipynb` to Google Colab
           - Follow the training instructions
           - Download `trained_models.zip`
        
        2. **Extract model files** to the correct location:
           ```
           streamlit_app/
           └── models/
               ├── career_model_cpu.pth
               ├── label_encoder.pkl
               ├── career_embeddings.npy
               └── model_metadata.json
           ```
        
        3. **Restart the application**
        
        📚 See the documentation for detailed instructions.
        """)
        return False
    
    return True

def main():
    # Header
    st.markdown('<h1 class="main-header">🚀 Advanced AI Career Bot</h1>', unsafe_allow_html=True)
    st.markdown(
        '<p class="sub-header">Discover Your Perfect Career Path with AI-Powered Multi-Source Intelligence | PyTorch 2.6+ Compatible</p>',
        unsafe_allow_html=True
    )
    
    # Check setup first
    if not check_setup():
        return
    
    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/clouds/200/000000/business-building.png", width=150)
        
        # Model status
        st.markdown("### 🔧 System Status")
        
        if st.session_state.model_loaded:
            st.markdown('<span class="status-badge status-success">✅ Model Loaded</span>', unsafe_allow_html=True)
            
            # Display model info
            model_info = get_model_info()
            if model_info:
                with st.expander("📊 Model Information"):
                    st.json({
                        "Version": model_info.get('version', 'N/A'),
                        "Training Date": model_info.get('training_date', 'N/A'),
                        "Number of Careers": model_info.get('num_classes', 'N/A'),
                        "Model Type": model_info['model_config']['base_model']
                    })
        else:
            st.markdown('<span class="status-badge status-error">⚠️ Model Not Loaded</span>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("## 🎯 Features")
        st.markdown("""
        - ✅ **Multi-Source Training** - Career data, skills, jobs, books
        - 🤖 **OpenRouter AI Agent** - Powered by multiple LLMs
        - 🗺️ **roadmap.sh Integration** - Real-world career roadmaps
        - 📚 **Smart Book Recommendations** - Curated learning resources
        - 💰 **Salary Insights** - Industry-standard compensation
        - 🎓 **Learning Paths** - Courses, certifications, projects
        - 🔧 **PyTorch 2.6+ Compatible** - Latest security standards
        """)
        
        st.markdown("---")
        
        # OpenRouter API Key
        st.markdown("### 🔑 OpenRouter API Key")
        api_key = st.text_input(
            "Enter your OpenRouter API key",
            type="password",
            help="Get your API key from https://openrouter.ai"
        )
        
        if api_key:
            if st.session_state.openrouter_agent is None:
                try:
                    st.session_state.openrouter_agent = OpenRouterAgent(api_key)
                    st.success("✅ OpenRouter Agent Connected!")
                except Exception as e:
                    st.error(f"❌ Failed to connect: {str(e)}")
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.info("""
        This AI Career Bot uses multiple data sources and advanced AI models
        to provide personalized career recommendations, learning paths, and
        interactive career guidance.
        
        **Version:** 3.0 (Fixed & Enhanced)  
        **Model:** Multi-Source Trained  
        **AI Agent:** OpenRouter  
        **PyTorch:** 2.6+ Compatible
        """)
        
        # Advanced options
        with st.expander("⚙️ Advanced Options"):
            if st.button("🔄 Reload Model"):
                st.session_state.model_loaded = False
                st.session_state.model_load_attempted = False
                get_cached_model.clear()
                st.rerun()
    
    # Main content tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🎯 Career Matching",
        "🗺️ Career Roadmap",
        "📚 Book Recommendations",
        "💬 AI Career Coach",
        "📊 Interview Prep"
    ])
    
    # Tab 1: Career Matching
    with tab1:
        st.markdown("## 🎯 Find Your Perfect Career Match")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # User input
            st.markdown("### Tell us about yourself")
            
            user_description = st.text_area(
                "Describe your skills, interests, and career goals",
                placeholder="Example: I love working with data, solving complex problems, and building machine learning models. I have experience with Python and statistics...",
                height=150
            )
            
            col_a, col_b = st.columns(2)
            
            with col_a:
                skills = st.multiselect(
                    "Select your core skills",
                    ["Python", "JavaScript", "Java", "C++", "SQL", "Machine Learning",
                     "Data Analysis", "Web Development", "Mobile Development", "Cloud Computing",
                     "DevOps", "Cybersecurity", "UI/UX Design", "Project Management", 
                     "Docker", "Kubernetes", "React", "Node.js", "TensorFlow", "PyTorch"]
                )
            
            with col_b:
                experience = st.select_slider(
                    "Experience Level",
                    options=["Beginner", "Intermediate", "Advanced", "Expert"]
                )
            
            education = st.selectbox(
                "Education Background",
                ["High School", "Associate Degree", "Bachelor's Degree", 
                 "Master's Degree", "PhD", "Self-Taught", "Bootcamp Graduate"]
            )
            
            if st.button("🔍 Get Career Recommendations", use_container_width=True):
                if not user_description:
                    st.warning("⚠️ Please describe your skills and interests first!")
                else:
                    with st.spinner("🤔 Analyzing your profile with AI..."):
                        try:
                            # Load model if not loaded
                            if not st.session_state.model_loaded and not st.session_state.model_load_attempted:
                                st.session_state.model_load_attempted = True
                                if get_cached_model():
                                    st.session_state.model_loaded = True
                                else:
                                    st.error("❌ Failed to load model. Please check the setup instructions in the sidebar.")
                                    st.stop()
                            
                            # Create enhanced query
                            enhanced_query = f"{user_description} Skills: {', '.join(skills)}. Experience: {experience}. Education: {education}."
                            
                            # Get recommendations
                            recommendations = get_career_recommendations(enhanced_query, top_k=5)
                            
                            if recommendations:
                                st.session_state.recommendations = recommendations
                                st.success("✅ Analysis complete! See your recommendations below.")
                            else:
                                st.warning("⚠️ No recommendations generated. Please try again with more details.")
                        
                        except Exception as e:
                            st.error(f"❌ Error: {str(e)}")
                            with st.expander("🔍 Error Details"):
                                st.code(traceback.format_exc())
                            st.info("💡 Tip: Make sure the model files are properly extracted to the 'models/' directory")
        
        with col2:
            st.markdown("### 💡 Quick Tips")
            st.info("""
            **For best results:**
            
            1. ✍️ Be specific about your skills
            2. 💻 Mention technologies you know
            3. ❤️ Describe what you enjoy doing
            4. 🚀 Include any projects or experience
            5. 🎯 Mention your career goals
            6. 📚 Add your learning interests
            """)
            
            with st.expander("📖 Example Descriptions"):
                st.markdown("""
                **Example 1: Data Science**
                > "I love analyzing data and finding patterns. I'm proficient in Python, 
                > pandas, and scikit-learn. I enjoy creating visualizations and building 
                > predictive models. Looking to work with big data and ML."
                
                **Example 2: Web Development**
                > "I enjoy creating beautiful user interfaces and interactive websites. 
                > I know React, JavaScript, CSS, and have built several web applications. 
                > I want to become a full-stack developer."
                
                **Example 3: DevOps**
                > "I'm passionate about automation and infrastructure. I have experience 
                > with Docker, Kubernetes, CI/CD pipelines, and cloud platforms. 
                > Looking to work in cloud engineering."
                
                **Example 4: Mobile Development**
                > "I love building mobile apps that solve real problems. I have experience
                > with React Native and Flutter. I enjoy UI/UX design and want to create
                > apps that millions of people use."
                """)
        
        # Display recommendations
        if st.session_state.recommendations:
            st.markdown("---")
            st.markdown("## 🎓 Your Career Recommendations")
            
            for i, rec in enumerate(st.session_state.recommendations, 1):
                with st.container():
                    st.markdown(f"""
                    <div class="career-card">
                        <h2 style="margin:0; color:white;">#{i} {rec['career']}</h2>
                        <div class="confidence-badge">Confidence: {rec['confidence']:.1f}% | Method: {rec['method'].title()}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("### 📚 Learning Resources")
                        try:
                            resources = get_learning_resources(rec['career'])
                            
                            if resources and resources.get('courses'):
                                st.markdown("**Recommended Courses:**")
                                for course in resources['courses'][:3]:
                                    st.markdown(f"- {course}")
                            
                            if resources and resources.get('certifications'):
                                st.markdown("**Certifications:**")
                                for cert in resources['certifications'][:2]:
                                    st.markdown(f"- {cert}")
                            
                            if resources and resources.get('skills'):
                                st.markdown("**Key Skills:**")
                                st.markdown(", ".join(resources['skills'][:5]))
                        except Exception as e:
                            st.info("Learning resources will be available soon")
                    
                    with col2:
                        st.markdown("### 💰 Salary Information")
                        try:
                            salary_info = get_salary_info(rec['career'])
                            
                            if salary_info:
                                st.metric("Entry Level", salary_info.get('entry', 'N/A'))
                                st.metric("Mid Level", salary_info.get('mid', 'N/A'))
                                st.metric("Senior Level", salary_info.get('senior', 'N/A'))
                        except Exception as e:
                            st.info("Salary information will be available soon")
                    
                    st.markdown("---")
    
    # Tab 2: Career Roadmap
    with tab2:
        st.markdown("## 🗺️ Career Learning Roadmap")
        st.markdown("*Powered by [roadmap.sh](https://roadmap.sh)*")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            selected_career = st.selectbox(
                "Select a career path to explore",
                ["Frontend Developer", "Backend Developer", "Full Stack Developer",
                 "DevOps Engineer", "Data Scientist", "Machine Learning Engineer",
                 "Cybersecurity Engineer", "Mobile Developer", "Cloud Engineer",
                 "AI Engineer", "Game Developer", "Blockchain Developer",
                 "Data Engineer", "QA Engineer", "Product Manager"]
            )
        
        with col2:
            st.markdown("### 🎯 Roadmap Features")
            st.info("""
            - 📋 Step-by-step learning path
            - 🎓 Required skills
            - 📚 Resource recommendations
            - ⏱️ Time estimates
            - 🏆 Milestone achievements
            """)
        
        if st.button("📖 Load Career Roadmap", use_container_width=True):
            with st.spinner(f"Loading roadmap for {selected_career}..."):
                try:
                    roadmap = fetch_career_roadmap(selected_career)
                    
                    if roadmap and roadmap.get('sections'):
                        st.success(f"✅ Roadmap loaded for {selected_career}")
                        
                        # Display roadmap sections
                        for idx, section in enumerate(roadmap['sections'], 1):
                            with st.expander(f"📍 Step {idx}: {section.get('title', 'Section')}", expanded=idx==1):
                                st.markdown(section.get('description', 'No description available'))
                                
                                if section.get('topics'):
                                    st.markdown("**Key Topics:**")
                                    for topic in section['topics']:
                                        st.markdown(f"- {topic}")
                                
                                if section.get('resources'):
                                    st.markdown("**Learning Resources:**")
                                    for resource in section['resources']:
                                        if isinstance(resource, dict):
                                            st.markdown(f"- [{resource.get('title', 'Resource')}]({resource.get('url', '#')})")
                                        else:
                                            st.markdown(f"- {resource}")
                    else:
                        st.warning("⚠️ Roadmap not available for this career path yet.")
                        st.info("💡 Try exploring the AI Career Coach tab for personalized guidance!")
                except Exception as e:
                    st.error(f"Error loading roadmap: {str(e)}")
                    st.info("💡 Try the AI Career Coach for alternative guidance")
    
    # Tab 3: Book Recommendations
    with tab3:
        st.markdown("## 📚 Curated Book Recommendations")
        st.markdown("Find the best books to advance your career")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            career_for_books = st.selectbox(
                "Select your career interest",
                ["Data Science", "Machine Learning", "Software Engineering",
                 "Web Development", "DevOps", "Cybersecurity", "Cloud Computing",
                 "AI & Deep Learning", "Mobile Development", "Game Development",
                 "Product Management", "System Design", "Blockchain", "UI/UX Design"]
            )
        
        with col2:
            st.markdown("### 📖 Book Categories")
            st.info("""
            - 📘 Fundamentals
            - 🎓 Advanced Topics
            - 💼 Career Development
            - 🛠️ Practical Guides
            - 🧠 Best Practices
            """)
        
        if st.button("📖 Get Book Recommendations", use_container_width=True):
            try:
                books = recommend_books(career_for_books)
                
                if books:
                    st.markdown(f"### Top Books for {career_for_books}")
                    
                    cols = st.columns(2)
                    for idx, book in enumerate(books):
                        with cols[idx % 2]:
                            st.markdown(f"""
                            <div class="book-card">
                                <h4>📖 {book.get('title', 'Unknown Title')}</h4>
                                <p><strong>✍️ Author:</strong> {book.get('author', 'Unknown')}</p>
                                <p><strong>📊 Level:</strong> {book.get('level', 'All Levels')}</p>
                                <p>{book.get('description', 'No description available')}</p>
                                <p><em>⭐ Rating: {book.get('rating', 'N/A')}/5</em></p>
                            </div>
                            """, unsafe_allow_html=True)
                else:
                    st.info("Book recommendations will be available soon for this career")
            except Exception as e:
                st.error(f"Error loading books: {str(e)}")
    
    # Tab 4: AI Career Coach
    with tab4:
        st.markdown("## 💬 AI Career Coach")
        st.markdown("*Powered by OpenRouter - Access to 300+ AI models*")
        
        if not api_key:
            st.warning("⚠️ Please enter your OpenRouter API key in the sidebar to use the AI Career Coach")
            st.info("""
            **How to get started:**
            1. 🔗 Sign up at [OpenRouter](https://openrouter.ai)
            2. 🔑 Get your API key from the dashboard
            3. 📝 Enter it in the sidebar
            4. 💬 Start chatting with your AI career coach!
            
            **What you can ask:**
            - Career path recommendations
            - Skill development advice
            - Interview preparation tips
            - Salary negotiation strategies
            - Learning resource suggestions
            - Industry trends and insights
            """)
        else:
            # Chat interface
            st.markdown("### Ask me anything about your career!")
            
            # Display chat history
            for message in st.session_state.chat_history:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
            
            # User input
            user_input = st.chat_input("Ask about career paths, skills, salary, interview tips, etc.")
            
            if user_input:
                # Add user message
                st.session_state.chat_history.append({"role": "user", "content": user_input})
                
                with st.chat_message("user"):
                    st.markdown(user_input)
                
                # Get AI response
                with st.chat_message("assistant"):
                    with st.spinner("🤔 Thinking..."):
                        try:
                            response = st.session_state.openrouter_agent.get_career_advice(
                                user_input,
                                context=st.session_state.recommendations
                            )
                            st.markdown(response)
                            
                            # Add to history
                            st.session_state.chat_history.append({
                                "role": "assistant",
                                "content": response
                            })
                        except Exception as e:
                            st.error(f"Error getting response: {str(e)}")
            
            # Clear chat button
            col1, col2 = st.columns([3, 1])
            with col2:
                if st.button("🗑️ Clear Chat"):
                    st.session_state.chat_history = []
                    st.rerun()
    
    # Tab 5: Interview Prep
    with tab5:
        st.markdown("## 📊 Interview Preparation")
        
        col1, col2 = st.columns(2)
        
        with col1:
            interview_career = st.selectbox(
                "Select career to prepare for",
                ["Software Engineer", "Data Scientist", "DevOps Engineer",
                 "Frontend Developer", "Backend Developer", "Product Manager",
                 "Machine Learning Engineer", "Cybersecurity Engineer",
                 "Full Stack Developer", "Cloud Engineer", "Mobile Developer"]
            )
            
            interview_type = st.radio(
                "Interview Type",
                ["Technical Questions", "Behavioral Questions", "System Design", "Coding Practice"]
            )
        
        with col2:
            st.markdown("### 💡 Interview Tips")
            st.info("""
            **Preparation Checklist:**
            - ✅ Research the company
            - ✅ Review job description
            - ✅ Prepare STAR stories
            - ✅ Practice coding problems
            - ✅ Prepare questions to ask
            - ✅ Mock interviews
            - ✅ Review fundamentals
            """)
        
        if st.button("📝 Generate Interview Questions", use_container_width=True):
            if not api_key:
                st.warning("⚠️ Please enter your OpenRouter API key in the sidebar")
            else:
                with st.spinner("Generating interview questions..."):
                    try:
                        prompt = f"Generate 10 {interview_type.lower()} for a {interview_career} interview. Include the questions and brief answer guidelines."
                        
                        questions = st.session_state.openrouter_agent.get_career_advice(prompt)
                        st.markdown(questions)
                    except Exception as e:
                        st.error(f"Error generating questions: {str(e)}")
        
        st.markdown("---")
        st.markdown("### 🎯 Interview Best Practices")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            **Before Interview:**
            - 📚 Research company culture
            - 📋 Review job requirements
            - 💼 Prepare portfolio/projects
            - 🎯 Practice common questions
            - 👔 Professional appearance
            """)
        
        with col2:
            st.markdown("""
            **During Interview:**
            - 🗣️ Think out loud
            - ❓ Ask clarifying questions
            - 💡 Be honest about gaps
            - 😊 Show enthusiasm
            - 📝 Take notes
            """)
        
        with col3:
            st.markdown("""
            **After Interview:**
            - ✉️ Send thank you email
            - 📊 Review performance
            - 🔄 Follow up appropriately
            - 📈 Learn from feedback
            - 🎯 Continuous improvement
            """)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        st.error(f"Application Error: {str(e)}")
        with st.expander("🔍 Error Details"):
            st.code(traceback.format_exc())
