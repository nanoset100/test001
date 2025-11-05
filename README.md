# 개발자 포트폴리오 웹사이트 💻

Streamlit으로 만든 인터랙티브한 개발자 포트폴리오 웹사이트입니다.

## ✨ 주요 기능

- 📱 **반응형 디자인** - 모든 디바이스에서 최적화된 화면
- 🎨 **커스텀 CSS 스타일링** - 전문적이고 세련된 UI
- 💼 **프로젝트 포트폴리오 갤러리** - 카테고리별 필터링 가능
- 🛠️ **기술 스택 시각화** - 진행률 바로 숙련도 표시
- 📝 **경력 타임라인** - 상세한 경력 및 성과 정보
- 📧 **연락처 폼** - 실시간 입력값 검증
- 📄 **이력서 다운로드** - PDF 다운로드 기능
- 🔗 **소셜 미디어 통합** - GitHub, LinkedIn 등 링크

## 🚀 빠른 시작

### 1. 가상환경 생성 (권장)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

### 2. 패키지 설치

```bash
pip install -r requirements.txt
```

### 3. 애플리케이션 실행

```bash
streamlit run app.py
```

### 4. 브라우저에서 확인

브라우저가 자동으로 열리거나 `http://localhost:8501`로 접속하세요.

## 🎨 커스터마이징 가이드

### 1. 개인 정보 수정

`app.py` 파일에서 다음 항목들을 수정하세요:

- **이름 및 타이틀**: `show_home_page()` 함수의 main-header 부분
- **소개글**: About Me 섹션의 내용
- **연락처**: `show_contact_page()` 함수의 연락처 정보
- **소셜 미디어 링크**: 사이드바의 GitHub, LinkedIn, Email 링크

### 2. 프로필 사진 교체

```python
# app.py의 main() 함수에서
st.image("https://via.placeholder.com/150", width=150)
# 위 URL을 실제 프로필 사진 경로로 변경
st.image("assets/profile.jpg", width=150)
```

### 3. 프로젝트 추가/수정

`show_projects_page()` 함수의 `projects` 리스트에서 프로젝트 정보를 추가하거나 수정하세요:

```python
{
    "title": "프로젝트 제목",
    "category": "웹 개발",  # "웹 개발", "AI/ML", "모바일", "데이터 분석"
    "description": "프로젝트 설명",
    "tech_stack": ["Python", "React", "AWS"],
    "duration": "2024.01 - 2024.06 (6개월)",
    "role": "풀스택 개발자",
    "achievements": [
        "주요 성과 1",
        "주요 성과 2"
    ],
    "github": "https://github.com/username/project",
    "demo": "https://demo.example.com"
}
```

### 4. 기술 스택 수정

`show_skills_page()` 함수의 `skills_data` 딕셔너리에서 기술과 숙련도(%)를 수정하세요.

### 5. 경력 정보 수정

`show_experience_page()` 함수의 `experiences` 리스트에서 경력 정보를 수정하세요.

### 6. 색상 테마 변경

`apply_custom_css()` 함수에서 CSS 색상 코드를 변경하세요:

```css
.main-header {
    color: #1f77b4;  /* 메인 헤더 색상 */
}
.skill-badge {
    background-color: #1f77b4;  /* 스킬 뱃지 배경색 */
}
```

## 📁 프로젝트 구조

```
test001/
│
├── app.py              # 메인 애플리케이션 파일
├── requirements.txt    # 패키지 의존성
├── config.py          # 설정 파일 (선택사항)
├── README.md          # 프로젝트 문서
│
└── assets/            # 이미지 등 리소스 (생성 필요)
    ├── profile.jpg    # 프로필 사진
    └── resume.pdf     # 이력서 PDF
```

## 🌐 배포하기

### Streamlit Cloud (무료)

1. GitHub에 코드 푸시
2. [share.streamlit.io](https://share.streamlit.io) 방문
3. GitHub 저장소 연결
4. `app.py` 선택하여 배포

### 다른 배포 옵션

- **Heroku**: `Procfile` 생성 후 배포
- **AWS EC2**: 인스턴스에서 직접 실행
- **Docker**: 컨테이너화하여 배포

## 🛠️ 기술 스택

- **Frontend**: Streamlit
- **Language**: Python 3.8+
- **Styling**: Custom CSS
- **Data Visualization**: Plotly (선택사항)

## 📝 라이선스

MIT License - 자유롭게 사용, 수정, 배포 가능합니다.

## 💡 팁

1. **프로필 사진**: 150x150px 정사각형 이미지 사용 권장
2. **로딩 속도**: 이미지는 최적화하여 사용
3. **모바일 대응**: 기본적으로 반응형이지만, 긴 텍스트는 적절히 줄바꿈
4. **SEO**: Streamlit은 SPA이므로 SEO가 제한적 (필요시 별도 랜딩 페이지 고려)

## 🤝 기여

개선 사항이나 버그를 발견하시면 Issue를 등록해주세요!

## 📧 문의

- Email: your.email@example.com
- GitHub: [@yourusername](https://github.com/yourusername)

---

**Made with ❤️ using Streamlit**

