/**
 * external_library.js
 * Dash 앱의 assets 폴더에 위치하며, html.Script 태그를 통해 로드됩니다.
 */

// 1. 페이지 로드 시 즉시 실행되는 코드 블록 (즉시 실행 함수)
(function() {
    console.log("--- External Library Loaded ---");
    console.log("external_library.js 파일이 성공적으로 로드되고 실행되었습니다.");
    console.log("-----------------------------");

    // 로드 후 2초 뒤에 특정 요소의 내용을 변경하는 함수를 실행합니다.
    setTimeout(function() {
        if (typeof window.updateDashOutput === 'function') {
            window.updateDashOutput();
        }
    }, 2000);
})();


// 2. Dash 앱에서 호출할 수 있도록 전역(window) 객체에 함수를 정의합니다.
/**
 * 'output-div' ID를 가진 Dash 컴포넌트의 innerHTML을 변경하는 함수입니다.
 * Dash의 컴포넌트를 직접 조작하는 예시이므로 주의하여 사용해야 합니다.
 */
window.updateDashOutput = function() {
    const outputElement = document.getElementById('output-div');

    if (outputElement) {
        outputElement.innerHTML = "<strong>✅ 외부 JS 라이브러리가 DOM을 조작했습니다!</strong>";
        outputElement.style.color = 'red';
        outputElement.style.border = '1px dashed red';
        outputElement.style.padding = '10px';
    } else {
        console.error("ID 'output-div'를 가진 요소를 찾을 수 없습니다.");
    }
};