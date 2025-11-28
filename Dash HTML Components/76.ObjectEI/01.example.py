# 단계별 지침, 순위 지정, 시간 순서가 중요한 항목의 나열 등 항목의 순서가 의미를 가질 때 사용합니다.

from dash import Dash, html

app = Dash(__name__)

# 예시 PDF URL (실제로는 접근 가능한 경로를 사용해야 함)
PDF_URL = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"

app.layout = html.Div([

    html.H2("html.ObjectEl을 사용한 PDF 삽입"),
    
    html.P("이 영역은 외부 PDF 문서를 삽입하여 표시합니다."),

    # 🌟 html.ObjectEl 사용 예시: PDF 삽입 🌟
    html.ObjectEl(
        # data: 삽입할 리소스의 URL (PDF)
        data=PDF_URL,
        
        # type: 리소스의 MIME 타입 (PDF)
        type="application/pdf",
        
        # 크기 설정
        width="600",
        height="400",
        
        # children: 리소스 로드 실패 시 표시될 대체 콘텐츠 (Fallback)
        children=[
            html.P(f"🚨 오류: PDF 문서({PDF_URL})를 표시할 수 없습니다."),
            html.A("여기를 클릭하여 PDF를 직접 다운로드하세요.", href=PDF_URL)
        ],
        id="pdf-embedder"
    ),
    
    html.Hr(),
    
    html.P("브라우저가 PDF 뷰어를 지원하지 않거나 파일 로드에 실패하면 대체 콘텐츠가 표시됩니다.")
])

if __name__ == '__main__':
    app.run(debug=True)