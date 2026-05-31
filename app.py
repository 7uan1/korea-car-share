from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

page = '''
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>대학생 AI 카셰어링 | 최종 결과물</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/font-awesome@4.7.0/css/font-awesome.min.css">
    <style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: "Noto Sans KR", "Malgun Gothic", sans-serif;
}
body {
    background: linear-gradient(135deg, #5B7CF3 0%, #8259D9 100%);
    min-height: 100vh;
}
.container {
    width: 92%;
    max-width: 440px;
    margin: 20px auto;
}
.login-box {
    background: rgba(255,255,255,0.96);
    padding: 40px 30px;
    border-radius: 24px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.18);
    backdrop-filter: blur(12px);
    text-align: center;
    animation: fadeIn 0.6s ease;
}
.login-box h2 {
    color: #5B7CF3;
    margin-bottom: 30px;
    font-size: 26px;
}
.input-group {
    position: relative;
    margin: 16px 0;
}
.input-group i {
    position: absolute;
    left: 16px;
    top: 50%;
    transform: translateY(-50%);
    color: #8259D9;
    font-size: 18px;
}
.input-group input {
    width: 100%;
    padding: 16px 16px 16px 48px;
    border: 1px solid #e2e2e2;
    border-radius: 14px;
    font-size: 15px;
    background: #f9f9ff;
}
.input-group input:focus {
    border-color: #5B7CF3;
    outline: none;
    box-shadow: 0 0 0 4px rgba(91,124,243,0.15);
}
.btn-primary {
    width: 100%;
    padding: 16px;
    background: linear-gradient(135deg, #5B7CF3, #8259D9);
    color: #fff;
    border: none;
    border-radius: 14px;
    font-size: 16px;
    font-weight: 600;
    cursor: pointer;
    margin-top: 18px;
    transition: 0.3s;
}
.btn-primary:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 20px rgba(91,124,243,0.3);
}
.main-page { display: none; }
.nav-bar {
    display: flex;
    justify-content: space-around;
    background: rgba(255,255,255,0.96);
    padding: 14px 0;
    border-radius: 20px;
    margin-bottom: 20px;
}
.nav-item {
    text-align: center;
    color: #777;
    cursor: pointer;
    font-size: 13px;
}
.nav-item.active { color: #5B7CF3; }
.nav-item i {
    font-size: 22px;
    margin-bottom: 4px;
    display: block;
}
.tab-content {
    background: rgba(255,255,255,0.96);
    border-radius: 24px;
    padding: 25px;
}
.tab { display: none; }
.tab.active { display: block; }
.car-item {
    background: #f5f7ff;
    padding: 20px;
    border-radius: 16px;
    margin: 14px 0;
    border-left: 5px solid #5B7CF3;
}
.time {
    color: #8259D9;
    font-weight: 600;
    margin-top: 6px;
}
.ai-section {
    text-align: center;
    padding: 15px 0;
}
.ai-icon {
    font-size: 55px;
    color: #5B7CF3;
    margin-bottom: 15px;
    animation: pulse 2.2s infinite ease-in-out;
}
.map-box {
    width: 100%;
    height: 180px;
    background: #eef2ff;
    border-radius: 16px;
    margin: 18px 0;
    position: relative;
    overflow: hidden;
}
.route-line {
    position: absolute;
    top: 50%;
    left: 10%;
    width: 80%;
    height: 4px;
    background: linear-gradient(90deg,#5B7CF3,#8259D9);
    border-radius: 2px;
}
.car-dot {
    width: 16px;
    height: 16px;
    background: #5B7CF3;
    border-radius: 50%;
    position: absolute;
    top: -6px;
    left: 0%;
    animation: moveRoute 4s linear infinite;
}
.ai-result {
    margin-top: 20px;
    padding: 22px;
    background: #edf9f2;
    border-radius: 16px;
    text-align: left;
}
.hide { display: none; }
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes pulse {
    0%,100% { transform: scale(1); }
    50% { transform: scale(1.12); }
}
@keyframes moveRoute {
    0% { left: 0%; }
    100% { left: 90%; }
}
    </style>
</head>
<body>
    <div class="container">
        <div class="login-box" id="loginBox">
            <h2><i class="fa fa-car"></i> AI 대학생 카셰어링</h2>
            <div class="input-group">
                <i class="fa fa-user"></i>
                <input type="text" placeholder="학번 / 아이디">
            </div>
            <div class="input-group">
                <i class="fa fa-lock"></i>
                <input type="password" placeholder="비밀번호">
            </div>
            <button class="btn-primary" onclick="login()">로그인</button>
        </div>
        <div class="main-page" id="mainPage">
            <div class="nav-bar">
                <div class="nav-item active" onclick="switchTab('home', this)">
                    <i class="fa fa-home"></i><span>홈</span>
                </div>
                <div class="nav-item" onclick="switchTab('publish', this)">
                    <i class="fa fa-plus-circle"></i><span>등록</span>
                </div>
                <div class="nav-item" onclick="switchTab('aiMatch', this)">
                    <i class="fa fa-magic"></i><span>AI매칭</span>
                </div>
                <div class="nav-item" onclick="switchTab('my', this)">
                    <i class="fa fa-user-circle"></i><span>마이페이지</span>
                </div>
            </div>
            <div class="tab-content">
                <div class="tab active" id="home">
                    <h3>실시간 카셰어 정보</h3>
                    <div class="car-item">
                        <div>서울대학교 ↔ 강남역</div>
                        <div class="time">18:00 | 정원 2명</div>
                    </div>
                    <div class="car-item">
                        <div>인천대학교 ↔ 홍대입구</div>
                        <div class="time">19:30 | 정원 1명</div>
                    </div>
                    <div class="car-item">
                        <div>한양대학교 ↔ 용산역</div>
                        <div class="time">17:00 | 정원 3명</div>
                    </div>
                </div>
                <div class="tab" id="publish">
                    <h3>카셰어 직접 등록</h3>
                    <div class="input-group">
                        <i class="fa fa-map-pin"></i>
                        <input type="text" placeholder="출발지 입력">
                    </div>
                    <div class="input-group">
                        <i class="fa fa-flag-checkered"></i>
                        <input type="text" placeholder="도착지 입력">
                    </div>
                    <div class="input-group">
                        <i class="fa fa-calendar"></i>
                        <input type="text" placeholder="출발 시간">
                    </div>
                    <div class="input-group">
                        <i class="fa fa-users"></i>
                        <input type="text" placeholder="탑승 가능 인원">
                    </div>
                    <button class="btn-primary">카셰어 등록</button>
                </div>
                <div class="tab" id="aiMatch">
                    <div class="ai-section">
                        <div class="ai-icon"><i class="fa fa-robot"></i></div>
                        <h3>AI 지능형 경로 매칭 시스템</h3>
                        <p style="color:#666;margin:12px 0;">출발지·도착지 분석, 최적 동선 자동 계산</p>
                        <div class="map-box">
                            <div class="route-line">
                                <div class="car-dot"></div>
                            </div>
                            <div style="position:absolute;left:5%;top:40%;font-size:12px;">출발지</div>
                            <div style="position:absolute;right:5%;top:40%;font-size:12px;">도착지</div>
                        </div>
                        <button class="btn-primary" onclick="aiMatch()">AI 매칭 실행</button>
                        <div class="ai-result hide" id="aiResult">
                            <p><i class="fa fa-check-circle"></i> AI 경로 분석 완료</p>
                            <p>• 동선 일치 사용자 3명 자동 매칭</p>
                            <p>• 최단 거리·최소 비용 경로 최적화</p>
                        </div>
                    </div>
                </div>
                <div class="tab" id="my">
                    <h3>나의 정보</h3>
                    <div style="text-align:center;margin:24px 0;">
                        <div style="width:85px;height:85px;background:linear-gradient(135deg,#5B7CF3,#8259D9);border-radius:50%;margin:0 auto 15px;display:flex;align-items:center;justify-content:center;">
                            <i class="fa fa-user" style="color:#fff;font-size:32px;"></i>
                        </div>
                        <h4>대학생 회원</h4>
                        <p style="color:#777;">수도권 캠퍼스 이용자</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <script>
function login(){
    document.getElementById("loginBox").style.display = "none";
    document.getElementById("mainPage").style.display = "block";
}
function switchTab(tabName, el){
    document.querySelectorAll(".tab").forEach(t=>t.classList.remove("active"));
    document.getElementById(tabName).classList.add("active");
    document.querySelectorAll(".nav-item").forEach(n=>n.classList.remove("active"));
    el.classList.add("active");
}
function aiMatch(){
    document.getElementById("aiResult").classList.remove("hide");
}
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return page

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)