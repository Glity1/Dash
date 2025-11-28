# 이 코드는 Pandas DataFrame을 Dash의 html.Table로 변환해
# 실제 데이터(미국 농업 수출 통계)를 표로 보여주는 예제입니다.
# 목적: Dash 공식 튜토리얼의 generate_table 패턴을 익히고,
#       "열 이름을 자동으로 헤더로 쓰고, 여러 행을 반복해서 표시하는 방법"을 학습하기 위함입니다.

from dash import Dash, html
import pandas as pd

# 1. 샘플 데이터 로드
#    Plotly 공식 튜토리얼에서 사용하는 공개 CSV 파일입니다.
df = pd.read_csv(
    "https://gist.githubusercontent.com/chriddyp/"
    "c78bf172206ce24f77d6363a2d754b59/raw/"
    "c353e8ef842413cae56ae3920b8fd78468aa4cb2/"
    "usa-agricultural-exports-2011.csv"
)

# 2. DataFrame을 받아서 html.Table로 바꿔주는 함수
def generate_table(dataframe, max_rows=10):
    """
    dataframe: Pandas DataFrame
    max_rows : 최대 몇 행까지 보여줄지 (기본값 10)
    """
    # Thead: 열 이름(컬럼명)을 헤더로 사용
    header = html.Thead(
        html.Tr([
            html.Th(col) for col in dataframe.columns
        ])
    )

    # Tbody: 각 행을 순회하면서 <tr><td>...</td></tr> 만들어 주기
    body = html.Tbody([
        html.Tr([
            html.Td(dataframe.iloc[i][col]) for col in dataframe.columns
        ])
        for i in range(min(len(dataframe), max_rows))
    ])

    # Table: 헤더 + 본문 + 간단한 스타일
    return html.Table(
        children=[header, body],
        style={
            "borderCollapse": "collapse",
            "width": "100%",
        }
    )

# 3. Dash 앱 생성
app = Dash(__name__)

# 4. 레이아웃: 제목 + 테이블
app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 2: Pandas DataFrame → html.Table"),
        html.P("미국 주(State)별 농업 수출(2011) 데이터 상위 10행을 표로 출력"),
        generate_table(df, max_rows=10),
    ],
)

# 5. 앱 실행
if __name__ == "__main__":
    app.run(debug=True)
