// assets/custom-card.js 내용
class MyCard extends HTMLElement {
    constructor() {
      super(); // HTMLElement의 생성자 호출
      
      // Shadow DOM을 생성하고 컴포넌트를 격리
      const shadow = this.attachShadow({ mode: 'open' }); 
  
      // 컴포넌트의 템플릿 정의 (내부에 slot 태그 포함)
      shadow.innerHTML = `
        <style>
          .card {
            border: 3px solid #3498db;
            border-radius: 8px;
            padding: 15px;
            margin-bottom: 20px;
            background-color: #ecf0f1;
          }
          .header-area {
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
            margin-bottom: 10px;
          }
          /* header slot에 삽입된 콘텐츠의 스타일 */
          ::slotted([slot="header"]) {
            color: #e74c3c;
            font-weight: bold;
            font-size: 1.5em;
          }
        </style>
        
        <div class="card">
          <div class="header-area">
            <slot name="header">기본 헤더 (Header Slot)</slot>
          </div>
          
          <div class="body-area">
            <slot>기본 본문 (Default Slot)</slot>
          </div>
        </div>
      `;
    }
  }
  
  // 브라우저에 my-card라는 새 태그를 정의
  customElements.define('my-card', MyCard);