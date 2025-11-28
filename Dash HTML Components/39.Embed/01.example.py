# 웹페이지 내에 다양한 미디어 형식(예: PDF 파일, 플래시 애니메이션, 일부 오디오/비디오 파일)을 위한 외부 콘텐츠를 포함

import dash
from dash import html
import os

# 현재 파일(app.py)의 절대 경로 기준으로 assets/sample.pdf 위치 확인
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSET_PDF_PATH = os.path.join(BASE_DIR, "assets", "sample.pdf")

if not os.path.exists(ASSET_PDF_PATH):
    print(f"⚠ 경고: {ASSET_PDF_PATH} 파일이 존재하지 않습니다. 경로/파일명을 다시 확인해주세요.")


app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '800px', 'margin': '50px auto'},
    children=[
        html.H3("html.Embed 컴포넌트 예제 (PDF 삽입)"),
        
        html.P("아래는 html.Embed를 사용하여 삽입된 PDF 문서입니다."),
        
        # Embed 컴포넌트 사용:
        # src는 /assets/ 폴더 내 파일 경로가 됩니다.
        html.Embed(
            src='/assets/sample.pdf', 
            type='application/pdf',  # 삽입되는 콘텐츠의 MIME 타입 지정
            width='100%',            # 너비를 100%로 설정
            height='500px',          # 높이를 500px로 설정
            style={'border': '1px solid #ccc'}
        ),
        
        html.P(html.Em("브라우저가 PDF 뷰어를 지원해야 정상적으로 표시됩니다."))
    ]
)

if __name__ == '__main__':
    # 디버그 모드로 실행
    app.run(debug=True)