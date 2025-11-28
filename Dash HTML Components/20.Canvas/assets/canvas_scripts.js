// 전역 함수로 정의하여 디버깅 및 향후 콜백 사용을 용이하게 합니다.
function drawCanvas() {
    // 1. 캔버스 요소를 찾습니다.
    const canvas = document.getElementById('my-canvas');
    
    if (canvas) {
        // 캔버스를 찾았으므로 그림을 그립니다.
        const ctx = canvas.getContext('2d');
        
        if (ctx) {
            // 캔버스 크기 가져오기
            const w = canvas.width;
            const h = canvas.height;
            
            // 1. 배경을 빨간색으로 채우기 (눈에 띄는 색)
            ctx.fillStyle = 'red';
            ctx.fillRect(0, 0, w, h); 
            
            // 2. 노란색 텍스트 중앙에 배치
            ctx.fillStyle = 'yellow';
            ctx.font = '36px sans-serif';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText('그림 그리기 성공!', w / 2, h / 2);
            
            console.log("Canvas에 그림 그리기 성공. 인터벌 중지.");
            return true; // 성공
        }
    }
    console.log("Canvas 요소를 찾지 못함. 재시도.");
    return false; // 실패
}

// 2. 인터벌 설정: 캔버스 요소를 찾을 때까지 50ms마다 재시도
document.addEventListener("DOMContentLoaded", function() {
    let attempts = 0;
    const maxAttempts = 100; // 최대 5초(50ms * 100) 동안 시도
    
    const intervalId = setInterval(() => {
        if (drawCanvas() || attempts >= maxAttempts) {
            clearInterval(intervalId); // 성공하거나 최대 횟수에 도달하면 멈춤
        }
        attempts++;
    }, 50);
});