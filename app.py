"""
🎨 YEN NHI PORTFOLIO - STREAMLIT VERSION
Matching the elegant design from screenshots
With smooth animations and transitions
"""

import streamlit as st

# ===== PAGE CONFIG =====
st.set_page_config(
    page_title="Yen Nhi - Graphic Designer Portfolio",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ===== PREMIUM CSS WITH ANIMATIONS =====
def apply_elegant_css():
    st.markdown("""
    <style>
        /* Import Elegant Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700;900&family=Lato:wght@300;400;700&display=swap');
        
        /* Hide Streamlit Elements */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {visibility: hidden;}
        header {visibility: hidden;}
        
        /* Smooth Scrolling */
        html {
            scroll-behavior: smooth;
        }
        
        /* ===== GLOBAL STYLES ===== */
        .main {
            background-color: #F5F1E8;
            animation: fadeIn 0.8s ease;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
        
        /* Typography */
        h1, h2, h3, h4, h5, h6 {
            font-family: 'Playfair Display', serif;
            color: #2B1E4B;
            font-weight: 700;
        }
        
        p, li, span, div {
            font-family: 'Lato', sans-serif;
            color: #666666;
        }
        
        /* ===== NAVIGATION BAR ===== */
        .nav-container {
            background: #F5F1E8;
            padding: 1.5rem 0;
            text-align: center;
            border-bottom: 1px solid rgba(43, 30, 75, 0.1);
            position: sticky;
            top: 0;
            z-index: 1000;
            backdrop-filter: blur(10px);
            animation: slideDown 0.6s ease;
        }
        
        @keyframes slideDown {
            from {
                transform: translateY(-100%);
                opacity: 0;
            }
            to {
                transform: translateY(0);
                opacity: 1;
            }
        }
        
        .nav-container a {
            font-family: 'Lato', sans-serif;
            color: #2B1E4B;
            text-decoration: none;
            margin: 0 1.5rem;
            font-size: 1rem;
            font-weight: 400;
            transition: all 0.3s ease;
            position: relative;
            padding-bottom: 5px;
        }
        
        .nav-container a::after {
            content: '';
            position: absolute;
            bottom: 0;
            left: 50%;
            transform: translateX(-50%);
            width: 0;
            height: 2px;
            background: #FFB6C1;
            transition: width 0.3s ease;
        }
        
        .nav-container a:hover::after {
            width: 100%;
        }
        
        .nav-container a:hover {
            color: #FFB6C1;
        }
        
        /* ===== HERO SECTION ===== */
        .hero-container {
            text-align: center;
            padding: 8rem 2rem 6rem 2rem;
            animation: fadeInUp 1s ease;
        }
        
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(40px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .hero-subtitle {
            font-family: 'Lato', sans-serif;
            font-size: 1rem;
            letter-spacing: 6px;
            text-transform: uppercase;
            color: #FFB6C1;
            font-weight: 400;
            margin-bottom: 1.5rem;
            animation: fadeInUp 1s ease 0.2s both;
        }
        
        .hero-title {
            font-family: 'Playfair Display', serif;
            font-size: 7rem;
            font-weight: 900;
            color: #2B1E4B;
            margin: 1.5rem 0;
            line-height: 1;
            animation: fadeInUp 1s ease 0.4s both;
            letter-spacing: -2px;
        }
        
        .hero-role {
            font-family: 'Playfair Display', serif;
            font-size: 2rem;
            color: #666666;
            font-weight: 400;
            font-style: italic;
            margin: 2rem 0 1rem 0;
            animation: fadeInUp 1s ease 0.6s both;
        }
        
        .hero-location {
            font-family: 'Lato', sans-serif;
            font-size: 1.1rem;
            color: #666666;
            letter-spacing: 4px;
            text-transform: uppercase;
            animation: fadeInUp 1s ease 0.8s both;
            font-weight: 300;
        }
        
        /* ===== SECTION STYLING ===== */
        .section-container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 4rem 2rem;
            animation: fadeIn 0.8s ease;
        }
        
        .section-title {
            font-family: 'Playfair Display', serif;
            font-size: 4rem;
            font-weight: 700;
            color: #2B1E4B;
            margin-bottom: 1rem;
            position: relative;
            display: inline-block;
            animation: slideInLeft 0.8s ease;
        }
        
        @keyframes slideInLeft {
            from {
                opacity: 0;
                transform: translateX(-50px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
        
        .section-title::after {
            content: '';
            position: absolute;
            bottom: -10px;
            left: 0;
            width: 100px;
            height: 3px;
            background: #FFB6C1;
            animation: expandWidth 0.8s ease 0.3s both;
        }
        
        @keyframes expandWidth {
            from { width: 0; }
            to { width: 100px; }
        }
        
        /* ===== CONTENT BOXES ===== */
        .content-box {
            background: white;
            padding: 3rem;
            border-radius: 20px;
            margin: 2.5rem 0;
            box-shadow: 0 10px 40px rgba(0,0,0,0.05);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            animation: fadeInUp 0.8s ease;
        }
        
        .content-box:hover {
            transform: translateY(-8px);
            box-shadow: 0 20px 60px rgba(0,0,0,0.1);
        }
        
        .content-box p {
            font-size: 1.1rem;
            line-height: 1.9;
            color: #666666;
            margin: 1.2rem 0;
        }
        
        /* ===== VISION BOX (Dark Purple) ===== */
        .vision-box {
            background: #2B1E4B;
            padding: 4rem;
            border-radius: 25px;
            margin: 3rem 0;
            animation: fadeInUp 0.8s ease;
            transition: all 0.4s ease;
        }
        
        .vision-box:hover {
            transform: scale(1.02);
            box-shadow: 0 25px 70px rgba(43, 30, 75, 0.3);
        }
        
        .vision-title {
            font-family: 'Playfair Display', serif;
            font-size: 3.5rem;
            font-weight: 700;
            color: #FFE5B4;
            margin-bottom: 1rem;
            position: relative;
            display: inline-block;
        }
        
        .vision-title::after {
            content: '';
            position: absolute;
            bottom: -10px;
            left: 0;
            width: 80px;
            height: 3px;
            background: #FFB6C1;
        }
        
        .vision-box p {
            color: white;
            font-size: 1.2rem;
            line-height: 2;
            margin: 2rem 0;
        }
        
        /* ===== EDUCATION BOX ===== */
        .education-header {
            font-family: 'Playfair Display', serif;
            font-size: 2rem;
            font-weight: 700;
            color: #2B1E4B;
            margin-bottom: 0.5rem;
        }
        
        .education-subheader {
            font-family: 'Lato', sans-serif;
            font-size: 1.1rem;
            color: #FFB6C1;
            margin-bottom: 3rem;
            font-weight: 400;
        }
        
        .education-section-title {
            font-family: 'Playfair Display', serif;
            font-size: 1.5rem;
            font-weight: 700;
            color: #2B1E4B;
            margin: 2.5rem 0 1.5rem 0;
        }
        
        /* ===== LISTS ===== */
        .custom-list {
            list-style: none;
            padding-left: 0;
        }
        
        .custom-list li {
            padding: 0.8rem 0;
            padding-left: 2rem;
            position: relative;
            font-size: 1.05rem;
            color: #666666;
            line-height: 1.8;
            transition: all 0.3s ease;
            animation: fadeIn 0.6s ease both;
        }
        
        .custom-list li:nth-child(1) { animation-delay: 0.1s; }
        .custom-list li:nth-child(2) { animation-delay: 0.2s; }
        .custom-list li:nth-child(3) { animation-delay: 0.3s; }
        .custom-list li:nth-child(4) { animation-delay: 0.4s; }
        .custom-list li:nth-child(5) { animation-delay: 0.5s; }
        .custom-list li:nth-child(6) { animation-delay: 0.6s; }
        
        .custom-list li:before {
            content: "→";
            position: absolute;
            left: 0;
            color: #FFB6C1;
            font-weight: bold;
            transition: all 0.3s ease;
        }
        
        .custom-list li:hover {
            transform: translateX(10px);
            color: #2B1E4B;
        }
        
        .custom-list li:hover:before {
            color: #2B1E4B;
        }
        
        /* ===== SKILLS SECTION ===== */
        .skills-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(450px, 1fr));
            gap: 3rem;
            margin: 3rem 0;
        }
        
        .skill-box {
            background: white;
            padding: 3rem;
            border-radius: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.05);
            transition: all 0.4s ease;
            animation: fadeInUp 0.8s ease;
        }
        
        .skill-box:hover {
            transform: translateY(-10px);
            box-shadow: 0 20px 60px rgba(0,0,0,0.1);
        }
        
        .skill-box h3 {
            font-family: 'Playfair Display', serif;
            font-size: 2rem;
            font-weight: 700;
            color: #2B1E4B;
            margin-bottom: 2rem;
        }
        
        .skill-box ul {
            list-style: none;
            padding-left: 0;
        }
        
        .skill-box li {
            padding: 0.8rem 0;
            padding-left: 2rem;
            position: relative;
            font-size: 1.05rem;
            color: #666666;
            transition: all 0.3s ease;
        }
        
        .skill-box li:before {
            content: "•";
            position: absolute;
            left: 0;
            color: #FFB6C1;
            font-size: 1.5rem;
        }
        
        .skill-box li:hover {
            transform: translateX(10px);
            color: #2B1E4B;
        }
        
        /* ===== EXPERIENCE CARD ===== */
        .experience-card {
            background: white;
            padding: 3rem;
            border-radius: 20px;
            margin: 3rem 0;
            border-left: 5px solid #FFB6C1;
            box-shadow: 0 10px 40px rgba(0,0,0,0.05);
            transition: all 0.4s ease;
            animation: fadeInUp 0.8s ease;
        }
        
        .experience-card:hover {
            transform: translateX(15px);
            box-shadow: 0 20px 60px rgba(255,182,193,0.2);
            border-left-width: 8px;
        }
        
        .experience-header {
            font-family: 'Playfair Display', serif;
            font-size: 2rem;
            font-weight: 700;
            color: #2B1E4B;
            margin-bottom: 0.5rem;
        }
        
        .experience-role {
            font-family: 'Lato', sans-serif;
            font-size: 1.1rem;
            color: #FFB6C1;
            font-style: italic;
            margin-bottom: 2rem;
        }
        
        .experience-date {
            font-family: 'Lato', sans-serif;
            font-size: 1rem;
            color: #999999;
            font-style: italic;
        }
        
        /* ===== PROJECT CARDS ===== */
        .project-card {
            background: white;
            border-radius: 25px;
            overflow: hidden;
            box-shadow: 0 15px 50px rgba(0,0,0,0.08);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            animation: fadeInUp 0.8s ease;
            margin: 2rem 0;
        }
        
        .project-card:hover {
            transform: translateY(-15px);
            box-shadow: 0 25px 70px rgba(0,0,0,0.15);
        }
        
        .project-image {
            width: 100%;
            height: 300px;
            object-fit: cover;
            transition: transform 0.5s ease;
        }
        
        .project-card:hover .project-image {
            transform: scale(1.08);
        }
        
        .project-content {
            padding: 2.5rem;
        }
        
        .project-title {
            font-family: 'Playfair Display', serif;
            font-size: 1.8rem;
            font-weight: 700;
            color: #2B1E4B;
            margin-bottom: 1.5rem;
        }
        
        .project-description {
            font-family: 'Lato', sans-serif;
            font-size: 1.05rem;
            line-height: 1.8;
            color: #666666;
            margin-bottom: 1.5rem;
        }
        
        .project-tools {
            display: flex;
            gap: 1rem;
            flex-wrap: wrap;
            margin: 1.5rem 0;
        }
        
        .tool-tag {
            background: #F5F1E8;
            padding: 0.5rem 1.2rem;
            border-radius: 20px;
            font-family: 'Lato', sans-serif;
            font-size: 0.9rem;
            color: #2B1E4B;
            border: 1px solid #FFB6C1;
            transition: all 0.3s ease;
        }
        
        .tool-tag:hover {
            background: #FFB6C1;
            color: white;
            transform: translateY(-3px);
        }
        
        .project-outcome {
            background: #FFF5F7;
            padding: 1.2rem;
            border-radius: 10px;
            border-left: 4px solid #FFB6C1;
            margin-top: 1.5rem;
        }
        
        .project-outcome p {
            margin: 0;
            color: #2B1E4B;
            font-weight: 600;
        }
        
        /* ===== IMAGES ===== */
        .stImage {
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            transition: all 0.4s ease;
            animation: fadeIn 0.8s ease;
        }
        
        .stImage:hover {
            transform: scale(1.05);
            box-shadow: 0 20px 50px rgba(0,0,0,0.15);
        }
        
        /* Image Grid for Skills/Experience */
        .image-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1.5rem;
            margin: 2rem 0;
        }
        
        .image-grid img {
            width: 100%;
            height: 200px;
            object-fit: cover;
            border-radius: 15px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
            transition: all 0.4s ease;
            animation: fadeIn 0.8s ease;
        }
        
        .image-grid img:hover {
            transform: scale(1.08) rotate(2deg);
            box-shadow: 0 15px 40px rgba(0,0,0,0.2);
        }
        
        /* ===== RESPONSIVE ===== */
        @media (max-width: 768px) {
            .hero-title {
                font-size: 4rem;
            }
            
            .section-title {
                font-size: 2.5rem;
            }
            
            .nav-container a {
                display: block;
                margin: 0.5rem 0;
            }
            
            .skills-grid {
                grid-template-columns: 1fr;
            }
            
            .content-box,
            .vision-box {
                padding: 2rem;
            }
        }
        
        @media (max-width: 480px) {
            .hero-title {
                font-size: 3rem;
            }
            
            .hero-role {
                font-size: 1.5rem;
            }
        }
        
        /* ===== ANIMATIONS FOR IMAGES ===== */
        @keyframes imageZoom {
            0% { transform: scale(1); }
            50% { transform: scale(1.05); }
            100% { transform: scale(1); }
        }
        
        /* Stagger animation for multiple items */
        .stagger-item {
            animation: fadeInUp 0.6s ease both;
        }
        
        .stagger-item:nth-child(1) { animation-delay: 0.1s; }
        .stagger-item:nth-child(2) { animation-delay: 0.2s; }
        .stagger-item:nth-child(3) { animation-delay: 0.3s; }
        .stagger-item:nth-child(4) { animation-delay: 0.4s; }
    </style>
    """, unsafe_allow_html=True)

apply_elegant_css()

# ===== NAVIGATION =====
st.markdown("""
<div class='nav-container'>
    <a href='#home'>Home</a>
    <a href='#about'>About</a>
    <a href='#vision'>Vision</a>
    <a href='#education'>Education</a>
    <a href='#skills'>Skills</a>
    <a href='#experience'>Experience</a>
    <a href='#projects'>Projects</a>
</div>
""", unsafe_allow_html=True)

# ===== CREATE PAGES =====
page = st.sidebar.radio("", ["Home", "About", "Vision", "Education", "Skills", "Experience", "Projects"], label_visibility="collapsed")

# ===== HOME PAGE =====
if page == "Home":
    st.markdown("""
    <div id='home' class='hero-container'>
        <div class='hero-subtitle'>PORTFOLIO</div>
        <h1 class='hero-title'>YEN NHI</h1>
        <div class='hero-role'>Graphic Designer Intern</div>
        <div class='hero-location'>HA NOI</div>
    </div>
    """, unsafe_allow_html=True)

# ===== ABOUT PAGE =====
elif page == "About":
    st.markdown("<div class='section-container'>", unsafe_allow_html=True)
    st.markdown("<h1 class='section-title'>About Me</h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1.2, 1])
    
    with col1:
        st.markdown("""
        <div class='content-box'>
            <p>Hello, I'm Yen Nhi, a passionate Graphic Design Intern candidate with a strong interest in visual communication and creative storytelling. I have hands-on experience in designing posters, banners, and digital content for student organizations and educational projects.</p>
            
            <p>With a background in Marketing and Communication activities, I understand not only how to design visually appealing products but also how to deliver messages effectively to target audiences. I enjoy transforming ideas into meaningful visuals and continuously improving my design skills through practice and real projects.</p>
            
            <p>I am currently seeking an internship opportunity where I can contribute my creativity, learn from professionals, and grow into a well-rounded graphic designer.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.image("https://images.unsplash.com/photo-1524758631624-e2822e304c36?w=800&h=1000&fit=crop", 
                 use_container_width=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

# ===== VISION PAGE =====
elif page == "Vision":
    st.markdown("<div class='section-container'>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='vision-box'>
        <h1 class='vision-title'>Vision</h1>
        <p>My vision is to become a professional graphic designer who creates impactful visual experiences that connect brands with people.</p>
        <p>I aim to develop strong design thinking, master industry-standard tools, and continuously explore new trends in digital design. In the long term, I hope to work in creative teams where collaboration, innovation, and storytelling play key roles in building meaningful products and campaigns.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

# ===== EDUCATION PAGE =====
elif page == "Education":
    st.markdown("<div class='section-container'>", unsafe_allow_html=True)
    st.markdown("<h1 class='section-title'>Education</h1>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='content-box'>
        <div class='education-header'>Second-year student in Economics</div>
        <div class='education-subheader'>Foreign Trade University (FTU)</div>
        
        <div class='education-section-title'>Relevant Coursework</div>
        <ul class='custom-list'>
            <li>Marketing Fundamentals</li>
            <li>Digital Communication</li>
            <li>Consumer Behavior</li>
            <li>Branding Basics</li>
        </ul>
        
        <div class='education-section-title'>Additional Learning</div>
        <ul class='custom-list'>
            <li>Self-study Graphic Design via online courses and practice projects</li>
            <li>Experience in club media teams and event communication</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

# ===== SKILLS PAGE =====
elif page == "Skills":
    st.markdown("<div class='section-container'>", unsafe_allow_html=True)
    st.markdown("<h1 class='section-title'>Personal Skills</h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class='skill-box'>
            <h3>Hard Skills</h3>
            <ul>
                <li>Graphic Design: Canva, Adobe Illustrator, Photoshop</li>
                <li>Layout Design for posters, banners, social media posts</li>
                <li>Basic UI/Visual thinking for web content</li>
                <li>Branding fundamentals</li>
                <li>Content visualization</li>
                <li>Basic HTML/CSS</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        # Design showcase images
        st.markdown("<br>", unsafe_allow_html=True)
        cols = st.columns(3)
        images = [
            "https://images.unsplash.com/photo-1626785774573-4b799315345d?w=400&h=400&fit=crop",
            "https://images.unsplash.com/photo-1611224885990-ab7363d1f2a8?w=400&h=400&fit=crop",
            "https://images.unsplash.com/photo-1542744094-24638eff58bb?w=400&h=400&fit=crop"
        ]
        for col, img in zip(cols, images):
            with col:
                st.image(img, use_container_width=True)
    
    with col2:
        st.markdown("""
        <div class='skill-box'>
            <h3>Soft Skills</h3>
            <ul>
                <li>Creativity and visual storytelling</li>
                <li>Strong sense of responsibility</li>
                <li>Time management and deadline awareness</li>
                <li>Teamwork and communication</li>
                <li>Willingness to learn and adapt</li>
                <li>Attention to detail</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

# ===== EXPERIENCE PAGE =====
elif page == "Experience":
    st.markdown("<div class='section-container'>", unsafe_allow_html=True)
    st.markdown("<h1 class='section-title'>Experience</h1>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='experience-card'>
        <div class='experience-header'>IPC Organizations</div>
        <div class='experience-role'>Media & Marketing Member</div>
        <div class='experience-date'>[2024 – 2025]</div>
        
        <ul class='custom-list' style='margin-top: 2rem;'>
            <li>Designed posters, banners, and social media visuals for events and campaigns</li>
            <li>Collaborated with marketing teams to develop creative concepts</li>
            <li>Supported branding activities for workshops and seminars</li>
            <li>Assisted in content planning and visual direction</li>
            <li>Delivered designs under tight deadlines while maintaining quality</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Experience images grid
    cols = st.columns(4)
    exp_images = [
        "https://images.unsplash.com/photo-1557838923-2985c318be48?w=500&h=400&fit=crop",
        "https://images.unsplash.com/photo-1542744094-24638eff58bb?w=500&h=400&fit=crop",
        "https://images.unsplash.com/photo-1611224885990-ab7363d1f2a8?w=500&h=400&fit=crop",
        "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=500&h=400&fit=crop"
    ]
    for col, img in zip(cols, exp_images):
        with col:
            st.image(img, use_container_width=True)
    
    st.markdown("""
    <div class='experience-card'>
        <div class='experience-header'>NE Center</div>
        <div class='experience-role'>Teaching Assistant / Academic Support (Part-time)</div>
        
        <ul class='custom-list' style='margin-top: 2rem;'>
            <li>Designed simple learning materials and presentation slides</li>
            <li>Supported communication between teachers and students</li>
            <li>Developed visual content for educational purposes</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

# ===== PROJECTS PAGE =====
elif page == "Projects":
    st.markdown("<div class='section-container'>", unsafe_allow_html=True)
    st.markdown("<h1 class='section-title'>Projects</h1>", unsafe_allow_html=True)
    
    # Project 1
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("""
        <div class='project-card'>
            <img src='https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800&h=500&fit=crop' class='project-image'>
            <div class='project-content'>
                <h3 class='project-title'>Event Promotion Design – IP Day</h3>
                <p class='project-description'>Designed poster and digital banners for Intellectual Property Day. Created visual identity aligned with event theme and produced social media posts for promotion.</p>
                <div class='project-tools'>
                    <span class='tool-tag'>Canva</span>
                    <span class='tool-tag'>Illustrator</span>
                </div>
                <div class='project-outcome'>
                    <p><strong>Outcome:</strong> Increased event visibility and engagement</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='project-card'>
            <img src='https://images.unsplash.com/photo-1587825140708-dfaf72ae4b04?w=800&h=500&fit=crop' class='project-image'>
            <div class='project-content'>
                <h3 class='project-title'>Community Project – Glowbies</h3>
                <p class='project-description'>Designed branding materials for children-focused community project. Created posters and fundraising visuals while supporting storytelling through warm color palettes and friendly layouts.</p>
                <div class='project-tools'>
                    <span class='tool-tag'>Illustrator</span>
                    <span class='tool-tag'>Photoshop</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Project 2
    st.markdown("""
    <div class='project-card'>
        <img src='https://images.unsplash.com/photo-1541701494587-cb58502866ab?w=1400&h=500&fit=crop' class='project-image'>
        <div class='project-content'>
            <h3 class='project-title'>Educational Branding Content</h3>
            <p class='project-description'>Designed visuals for SAT and competency assessment preparation center. Created banners, thumbnails, and achievement boards with focus on clean layouts and clear information hierarchy.</p>
            <div class='project-tools'>
                <span class='tool-tag'>Photoshop</span>
                <span class='tool-tag'>Canva</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

# ===== FOOTER =====
st.markdown("""
<div style='text-align: center; padding: 3rem 2rem; margin-top: 4rem; border-top: 1px solid rgba(43, 30, 75, 0.1);'>
    <p style='font-family: Lato, sans-serif; color: #666666; margin: 0;'>
        © 2025 Yen Nhi - Graphic Designer Portfolio
    </p>
    <p style='font-family: Lato, sans-serif; color: #999999; margin: 0.5rem 0 0 0; font-size: 0.9rem;'>
        Designed with creativity and passion 🎨
    </p>
</div>
""", unsafe_allow_html=True)
