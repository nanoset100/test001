import streamlit as st
from pathlib import Path
import base64

# 페이지 설정
st.set_page_config(
    page_title="개발자 포트폴리오",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 커스텀 CSS
def apply_custom_css():
    """커스텀 스타일을 적용하는 함수"""
    st.markdown("""
        <style>
        .main-header {
            font-size: 3rem;
            font-weight: bold;
            color: #1f77b4;
            text-align: center;
            margin-bottom: 0;
        }
        .sub-header {
            font-size: 1.5rem;
            color: #666;
            text-align: center;
            margin-top: 0;
        }
        .section-header {
            font-size: 2rem;
            font-weight: bold;
            color: #2c3e50;
            border-bottom: 3px solid #1f77b4;
            padding-bottom: 10px;
            margin-top: 30px;
        }
        .skill-badge {
            display: inline-block;
            background-color: #1f77b4;
            color: white;
            padding: 5px 15px;
            border-radius: 20px;
            margin: 5px;
            font-size: 0.9rem;
        }
        .project-card {
            background-color: #f8f9fa;
            border-radius: 10px;
            padding: 20px;
            margin: 15px 0;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .contact-link {
            font-size: 1.1rem;
            margin: 10px 0;
        }
        </style>
    """, unsafe_allow_html=True)

def get_base64_file(file_path):
    """파일을 base64로 인코딩하는 함수 (다운로드용)"""
    try:
        with open(file_path, "rb") as file:
            return base64.b64encode(file.read()).decode()
    except FileNotFoundError:
        return None

def create_download_link(file_path, link_text):
    """다운로드 링크를 생성하는 함수"""
    file_base64 = get_base64_file(file_path)
    if file_base64:
        href = f'<a href="data:application/pdf;base64,{file_base64}" download="{Path(file_path).name}">{link_text}</a>'
        return href
    return f"<span style='color: red;'>파일을 찾을 수 없습니다: {file_path}</span>"

# 메인 페이지
def main():
    apply_custom_css()
    
    # 사이드바 네비게이션
    with st.sidebar:
        st.image("https://via.placeholder.com/150", width=150)  # 프로필 사진 (교체 필요)
        st.markdown("### 네비게이션")
        page = st.radio(
            "섹션 선택",
            ["🏠 홈", "💼 프로젝트", "🛠️ 기술 스택", "📝 경력", "📧 연락처"],
            label_visibility="collapsed"
        )
        
        st.markdown("---")
        st.markdown("### 소셜 미디어")
        st.markdown("[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/yourusername)")
        st.markdown("[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/yourusername)")
        st.markdown("[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:your.email@example.com)")
    
    # 페이지 라우팅
    if page == "🏠 홈":
        show_home_page()
    elif page == "💼 프로젝트":
        show_projects_page()
    elif page == "🛠️ 기술 스택":
        show_skills_page()
    elif page == "📝 경력":
        show_experience_page()
    elif page == "📧 연락처":
        show_contact_page()

def show_home_page():
    """홈 페이지를 표시하는 함수"""
    st.markdown('<h1 class="main-header">홍길동</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Full Stack Developer | AI/ML Enthusiast</p>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 소개 섹션
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<h2 class="section-header">👋 About Me</h2>', unsafe_allow_html=True)
        st.markdown("""
        안녕하세요! 저는 **5년 경력의 풀스택 개발자**입니다.
        
        - 🔭 현재 AI 기반 웹 애플리케이션 개발에 집중하고 있습니다
        - 🌱 최신 기술 트렌드를 학습하고 적용하는 것을 좋아합니다
        - 💡 복잡한 문제를 단순하고 효율적으로 해결하는 것을 추구합니다
        - 🎯 사용자 경험을 최우선으로 생각하며 개발합니다
        
        **주요 관심 분야:**
        - 웹 애플리케이션 개발 (React, Vue.js, Django, FastAPI)
        - 인공지능 및 머신러닝 (TensorFlow, PyTorch)
        - 클라우드 아키텍처 (AWS, GCP)
        - DevOps 및 자동화
        """)
    
    with col2:
        st.markdown('<h2 class="section-header">📊 통계</h2>', unsafe_allow_html=True)
        st.metric("총 프로젝트", "25+")
        st.metric("개발 경력", "5년")
        st.metric("기술 스택", "15+")
        st.metric("팀 프로젝트", "12개")
    
    st.markdown("---")
    
    # 하이라이트 프로젝트
    st.markdown('<h2 class="section-header">⭐ 주요 프로젝트</h2>', unsafe_allow_html=True)
    
    cols = st.columns(3)
    
    with cols[0]:
        with st.container():
            st.markdown("""
            <div class="project-card">
                <h3>🤖 AI 챗봇 플랫폼</h3>
                <p>GPT-4 기반 고객 상담 챗봇</p>
                <p><strong>기술:</strong> Python, FastAPI, React, OpenAI API</p>
            </div>
            """, unsafe_allow_html=True)
    
    with cols[1]:
        with st.container():
            st.markdown("""
            <div class="project-card">
                <h3>📱 전자상거래 플랫폼</h3>
                <p>월 10만 사용자의 쇼핑몰 구축</p>
                <p><strong>기술:</strong> Django, PostgreSQL, AWS</p>
            </div>
            """, unsafe_allow_html=True)
    
    with cols[2]:
        with st.container():
            st.markdown("""
            <div class="project-card">
                <h3>📊 데이터 분석 대시보드</h3>
                <p>실시간 비즈니스 인텔리전스 도구</p>
                <p><strong>기술:</strong> Streamlit, Pandas, Plotly</p>
            </div>
            """, unsafe_allow_html=True)

def show_projects_page():
    """프로젝트 페이지를 표시하는 함수"""
    st.markdown('<h1 class="section-header">💼 프로젝트 포트폴리오</h1>', unsafe_allow_html=True)
    
    # 프로젝트 필터
    project_category = st.selectbox(
        "카테고리 선택",
        ["전체", "웹 개발", "AI/ML", "모바일", "데이터 분석"]
    )
    
    st.markdown("---")
    
    # 프로젝트 목록
    projects = [
        {
            "title": "AI 기반 이미지 분류 시스템",
            "category": "AI/ML",
            "description": "딥러닝을 활용한 실시간 이미지 분류 및 객체 검출 시스템",
            "tech_stack": ["Python", "TensorFlow", "FastAPI", "Docker", "React"],
            "duration": "2024.03 - 2024.08 (6개월)",
            "role": "풀스택 개발자",
            "achievements": [
                "정확도 95% 이상의 이미지 분류 모델 구축",
                "실시간 처리 속도 100ms 이하 달성",
                "사용자 친화적인 웹 인터페이스 개발"
            ],
            "github": "https://github.com/yourusername/project1",
            "demo": "https://demo.example.com"
        },
        {
            "title": "전자상거래 플랫폼",
            "category": "웹 개발",
            "description": "확장 가능한 B2C 전자상거래 솔루션",
            "tech_stack": ["Django", "PostgreSQL", "Redis", "AWS", "Vue.js"],
            "duration": "2023.06 - 2024.02 (9개월)",
            "role": "백엔드 리드",
            "achievements": [
                "월 10만 활성 사용자 지원",
                "결제 시스템 통합 (PG사 3곳)",
                "관리자 대시보드 및 재고 관리 시스템 구축",
                "AWS 기반 자동 스케일링 구현"
            ],
            "github": "https://github.com/yourusername/project2",
            "demo": None
        },
        {
            "title": "실시간 데이터 분석 대시보드",
            "category": "데이터 분석",
            "description": "비즈니스 메트릭 실시간 모니터링 및 분석 도구",
            "tech_stack": ["Streamlit", "Pandas", "Plotly", "MongoDB", "Apache Kafka"],
            "duration": "2023.01 - 2023.05 (5개월)",
            "role": "데이터 엔지니어",
            "achievements": [
                "실시간 데이터 파이프라인 구축",
                "20개 이상의 인터랙티브 차트 개발",
                "자동 리포트 생성 기능 구현"
            ],
            "github": "https://github.com/yourusername/project3",
            "demo": "https://dashboard.example.com"
        },
        {
            "title": "모바일 SNS 애플리케이션",
            "category": "모바일",
            "description": "실시간 채팅 및 미디어 공유 기능을 갖춘 SNS",
            "tech_stack": ["React Native", "Firebase", "Node.js", "MongoDB"],
            "duration": "2022.08 - 2023.01 (6개월)",
            "role": "모바일 개발자",
            "achievements": [
                "iOS/Android 동시 출시",
                "WebSocket 기반 실시간 채팅 구현",
                "푸시 알림 시스템 구축",
                "5,000+ 다운로드 달성"
            ],
            "github": "https://github.com/yourusername/project4",
            "demo": None
        }
    ]
    
    # 카테고리 필터링
    filtered_projects = projects if project_category == "전체" else [p for p in projects if p["category"] == project_category]
    
    if not filtered_projects:
        st.warning("해당 카테고리에 프로젝트가 없습니다.")
        return
    
    # 프로젝트 카드 표시
    for idx, project in enumerate(filtered_projects):
        with st.expander(f"🚀 {project['title']}", expanded=(idx == 0)):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"**📝 설명:** {project['description']}")
                st.markdown(f"**📅 기간:** {project['duration']}")
                st.markdown(f"**👤 역할:** {project['role']}")
                
                st.markdown("**🎯 주요 성과:**")
                for achievement in project['achievements']:
                    st.markdown(f"- {achievement}")
            
            with col2:
                st.markdown("**🛠️ 기술 스택:**")
                for tech in project['tech_stack']:
                    st.markdown(f'<span class="skill-badge">{tech}</span>', unsafe_allow_html=True)
                
                st.markdown("")
                if project['github']:
                    st.markdown(f"[🔗 GitHub 저장소]({project['github']})")
                if project['demo']:
                    st.markdown(f"[🌐 라이브 데모]({project['demo']})")

def show_skills_page():
    """기술 스택 페이지를 표시하는 함수"""
    st.markdown('<h1 class="section-header">🛠️ 기술 스택</h1>', unsafe_allow_html=True)
    
    # 기술 스택 데이터
    skills_data = {
        "프로그래밍 언어": {
            "Python": 95,
            "JavaScript": 90,
            "TypeScript": 85,
            "Java": 75,
            "Go": 60
        },
        "프론트엔드": {
            "React": 90,
            "Vue.js": 85,
            "HTML/CSS": 95,
            "Tailwind CSS": 80,
            "Redux": 75
        },
        "백엔드": {
            "Django": 90,
            "FastAPI": 85,
            "Node.js": 80,
            "Express": 80,
            "Flask": 85
        },
        "데이터베이스": {
            "PostgreSQL": 85,
            "MongoDB": 80,
            "Redis": 75,
            "MySQL": 85,
            "Elasticsearch": 70
        },
        "AI/ML": {
            "TensorFlow": 80,
            "PyTorch": 75,
            "Scikit-learn": 85,
            "OpenAI API": 90,
            "Hugging Face": 75
        },
        "DevOps & 클라우드": {
            "Docker": 85,
            "Kubernetes": 70,
            "AWS": 80,
            "GCP": 65,
            "CI/CD": 80
        }
    }
    
    # 탭으로 카테고리 구분
    tabs = st.tabs(list(skills_data.keys()))
    
    for tab, (category, skills) in zip(tabs, skills_data.items()):
        with tab:
            st.markdown(f"### {category}")
            
            for skill_name, skill_level in skills.items():
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.markdown(f"**{skill_name}**")
                with col2:
                    st.progress(skill_level / 100)
                    st.caption(f"숙련도: {skill_level}%")
    
    st.markdown("---")
    
    # 자격증 및 교육
    st.markdown('<h2 class="section-header">📜 자격증 & 교육</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 자격증")
        st.markdown("""
        - 🏆 AWS Certified Solutions Architect (2023)
        - 🏆 Google Cloud Professional (2022)
        - 🏆 정보처리기사 (2020)
        - 🏆 SQLD (SQL Developer) (2021)
        """)
    
    with col2:
        st.markdown("### 교육 & 워크샵")
        st.markdown("""
        - 📚 Stanford CS229 - Machine Learning (온라인, 2023)
        - 📚 Advanced React Patterns (Udemy, 2022)
        - 📚 Kubernetes 실전 워크샵 (2023)
        - 📚 AWS re:Invent 참가 (2022)
        """)

def show_experience_page():
    """경력 페이지를 표시하는 함수"""
    st.markdown('<h1 class="section-header">📝 경력 사항</h1>', unsafe_allow_html=True)
    
    experiences = [
        {
            "company": "테크 스타트업 ABC",
            "position": "시니어 풀스택 개발자",
            "period": "2022.03 - 현재",
            "description": "AI 기반 SaaS 제품 개발 및 아키텍처 설계",
            "responsibilities": [
                "마이크로서비스 아키텍처 설계 및 구현",
                "AI 모델 서빙 인프라 구축",
                "주니어 개발자 3명 멘토링",
                "코드 리뷰 및 기술 스택 의사결정 주도"
            ],
            "achievements": [
                "서비스 응답 시간 40% 개선",
                "월간 활성 사용자 300% 증가",
                "테스트 커버리지 85% 달성"
            ]
        },
        {
            "company": "IT 솔루션 기업 XYZ",
            "position": "풀스택 개발자",
            "period": "2020.01 - 2022.02",
            "description": "전자상거래 및 ERP 시스템 개발",
            "responsibilities": [
                "웹 애플리케이션 프론트엔드/백엔드 개발",
                "RESTful API 설계 및 구현",
                "데이터베이스 최적화",
                "레거시 코드 리팩토링"
            ],
            "achievements": [
                "5개 이상의 프로젝트 성공적으로 완료",
                "쿼리 성능 60% 향상",
                "우수 사원상 수상 (2021)"
            ]
        }
    ]
    
    for idx, exp in enumerate(experiences):
        with st.container():
            st.markdown(f"### {exp['company']}")
            
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"**{exp['position']}**")
            with col2:
                st.markdown(f"*{exp['period']}*")
            
            st.markdown(f"_{exp['description']}_")
            
            col_resp, col_achv = st.columns(2)
            
            with col_resp:
                st.markdown("**주요 업무:**")
                for resp in exp['responsibilities']:
                    st.markdown(f"- {resp}")
            
            with col_achv:
                st.markdown("**주요 성과:**")
                for achv in exp['achievements']:
                    st.markdown(f"- ✅ {achv}")
            
            if idx < len(experiences) - 1:
                st.markdown("---")
    
    st.markdown("---")
    
    # 학력
    st.markdown('<h2 class="section-header">🎓 학력</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    ### 한국대학교
    **컴퓨터공학과 학사**  
    *2016.03 - 2020.02*
    
    - 학점: 4.0 / 4.5
    - 우등 졸업
    - 주요 과목: 자료구조, 알고리즘, 데이터베이스, 인공지능, 소프트웨어공학
    - 졸업 프로젝트: 딥러닝 기반 이미지 인식 시스템 (최우수상)
    """)

def show_contact_page():
    """연락처 페이지를 표시하는 함수"""
    st.markdown('<h1 class="section-header">📧 연락하기</h1>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### 💬 함께 일하고 싶으신가요?
        
        프로젝트 협업, 채용 문의, 기술 상담 등 언제든지 연락 주세요!
        24시간 내에 답변드리겠습니다.
        """)
        
        # 연락처 폼
        with st.form("contact_form"):
            name = st.text_input("이름 *", placeholder="홍길동")
            email = st.text_input("이메일 *", placeholder="example@email.com")
            subject = st.selectbox(
                "문의 유형 *",
                ["프로젝트 협업", "채용 문의", "기술 상담", "기타"]
            )
            message = st.text_area("메시지 *", placeholder="메시지를 입력해주세요...", height=200)
            
            submitted = st.form_submit_button("📤 메시지 보내기", use_container_width=True)
            
            if submitted:
                # 입력값 검증
                if not name or not email or not message:
                    st.error("❌ 모든 필수 항목을 입력해주세요.")
                elif "@" not in email:
                    st.error("❌ 올바른 이메일 주소를 입력해주세요.")
                else:
                    st.success("✅ 메시지가 성공적으로 전송되었습니다! 곧 연락드리겠습니다.")
                    st.balloons()
                    # 실제 구현시 이메일 전송 로직 추가
    
    with col2:
        st.markdown("### 📞 연락처 정보")
        st.markdown("""
        <div class="contact-link">
            📧 <strong>이메일</strong><br>
            your.email@example.com
        </div>
        <div class="contact-link">
            📱 <strong>전화</strong><br>
            +82 10-1234-5678
        </div>
        <div class="contact-link">
            📍 <strong>위치</strong><br>
            서울, 대한민국
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("### 🔗 소셜 미디어")
        st.markdown("""
        - [GitHub](https://github.com/yourusername)
        - [LinkedIn](https://linkedin.com/in/yourusername)
        - [Blog](https://yourblog.com)
        - [Twitter](https://twitter.com/yourusername)
        """)
        
        st.markdown("---")
        
        st.markdown("### 📄 이력서 다운로드")
        st.download_button(
            label="📥 PDF 이력서 다운로드",
            data="이력서 내용 (PDF 파일로 교체 필요)",
            file_name="resume.pdf",
            mime="application/pdf",
            use_container_width=True
        )

# 애플리케이션 실행
if __name__ == "__main__":
    main()

