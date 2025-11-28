# 웹 페이지 섹션이나 문서 전체에서 **가장 아래(바닥글)**에 위치하며, 섹션 관련 정보를 담기 위해 사용되는 시맨틱(Semantic) 태그

import dash
from dash import html
import datetime

# 현재 연도 가져오기
current_year = datetime.datetime.now().year

# 1. Dash 앱 초기화
app = dash.Dash(__name__)

# 2. 레이아웃 정의
app.layout = html.Div([
    # ===== 페이지 본문 내용 (예시) =====
    html.Header(
        html.H1("Dash 애플리케이션 제목"), 
        style={'textAlign': 'center', 'padding': '20px', 'backgroundColor': '#f0f0f0'}
    ),
    html.Div(
        [
            html.P("이곳은 애플리케이션의 주요 콘텐츠 영역입니다.", style={'marginBottom': '300px'}),
            html.P("스크롤을 내리면 바닥글(Footer)을 볼 수 있습니다.")
        ],
        style={'padding': '20px', 'minHeight': '50vh'}
    ),
    
    # --- 바닥글(Footer) 컴포넌트 시작 ---
    html.Footer(
        style={
            'backgroundColor': '#333',
            'color': 'white',
            'textAlign': 'center',
            'padding': '20px 0',
            # 바닥글이 페이지 하단에 고정되도록 스타일링할 수 있습니다.
            # 'position': 'sticky', 
            # 'bottom': '0',
            'width': '100%'
        },
        children=[
            # 1. 저작권 정보
            html.P(f"Copyright © {current_year} Dash Demo App. All rights reserved.", 
                   style={'marginBottom': '10px'}),
                   
            # 2. 관련 링크 목록
            html.Div([
                html.A("개인정보 처리방침", href="#privacy", style={'color': '#ccc', 'margin': '0 10px'}),
                html.Span("|", style={'color': '#555'}),
                html.A("이용약관", href="#terms", style={'color': '#ccc', 'margin': '0 10px'}),
                html.Span("|", style={'color': '#555'}),
                html.A("문의하기", href="mailto:support@example.com", style={'color': '#ccc', 'margin': '0 10px'}),
            ])
        ]
    )
    # --- 바닥글(Footer) 컴포넌트 끝 ---
])

# 3. 앱 실행
if __name__ == '__main__':
    app.run(debug=True)