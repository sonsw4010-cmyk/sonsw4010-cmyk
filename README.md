<!-- GitHub Profile README | sonsw4010-cmyk/sonsw4010-cmyk · SVG 에셋은 scripts/make_assets.py로 생성 -->

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/header-dark.svg"/><img src="assets/d3eed7cb/header-light.svg" width="100%" alt="손상우 Sangwoo Son — Vision AI 모델 학습부터 FastAPI · Django · Docker 서빙까지 연결하는 개발자입니다."/></picture>

<a href="#-projects"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/btn-projects-dark.svg"/><img src="assets/d3eed7cb/btn-projects-light.svg" height="36" alt="Projects"/></picture></a> <a href="#-tech-stack"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/btn-stack-dark.svg"/><img src="assets/d3eed7cb/btn-stack-light.svg" height="36" alt="Tech Stack"/></picture></a> <a href="https://sonsw4010-cmyk.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/btn-portfolio-dark.svg"/><img src="assets/d3eed7cb/btn-portfolio-light.svg" height="36" alt="Portfolio Site"/></picture></a> <a href="mailto:sonsw76@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/btn-email-dark.svg"/><img src="assets/d3eed7cb/btn-email-light.svg" height="36" alt="Email"/></picture></a>

</div>

<br/>

## 🚀 Projects

<a href="https://github.com/sonsw4010-cmyk/vision_action_platform"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/project-vision-dark.svg"/><img src="assets/d3eed7cb/project-vision-light.svg" width="100%" alt="01 Vision Action Platform: YOLO11 Pose 기반 17종 동작·이상행동 추론 및 스켈레톤 합성 웹 플랫폼 (LOSO 85.1%, Docker 5개 서비스)"/></picture></a>

영상 속 사람의 동작·이상행동 17종을 분석하는 웹 플랫폼 · 학습에 없던 사람 기준 정확도 <b>85.1%</b>

<a href="https://github.com/sonsw4010-cmyk/vision_action_platform"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/btn-github-dark.svg"/><img src="assets/d3eed7cb/btn-github-light.svg" height="36" alt="GitHub Repo"/></picture></a>

<details>
<summary><b>자세히 보기</b></summary>
<br/>
<table>
<tr><td width="80" nowrap><b>역할</b></td><td><b>6인 팀 공동 개발</b> (17종 동작 모션 캡처 공동 촬영 · 5-컨테이너 비동기 AI 서빙 파이프라인 · Django/DRF 웹 · DB 모델링 · SSRF 방어 · 대시보드 공동 구현)</td></tr>
<tr><td nowrap><b>문제</b></td><td>무인 매장·작업장 영상 및 실시간 IP Webcam 스트림에서 여러 사람의 동작·이상행동 17종을 비동기로 추론하고, 결과 영상과 통계를 한 화면에서 관리</td></tr>
<tr><td nowrap><b>한 일</b></td><td><code>YOLOv11 Pose</code> 관절 추출 → 30-Step 정규화 시퀀스 + 운동학 요약 특징(<b>1,226차원</b>) → Random Forest(<code>n_estimators=1000</code>, 증강 2,940 클립) · <b>Django/DRF</b> → <b>Redis · Celery</b> 비동기 큐 → <b>FastAPI</b> 추론 → 스켈레톤 합성 영상 생성(<code>annotator.py</code>) → PostgreSQL 1:N(<code>AnalysisJob</code>–<code>PersonPrediction</code>) 저장 · <b>Docker Compose 5개 서비스</b> · 사설망 IP 제한(SSRF 방지) · Chart.js 관리자 대시보드</td></tr>
<tr><td nowrap><b>결과</b></td><td>처음 보는 사람(Unseen Subject LOSO) 정확도 <b>85.1%</b> · Macro F1 <b>0.851</b> (측면 T02 테스트 <b>88.2%</b>) · 업로드/IP Webcam 실패 시 크래시 없이 <code>FAILURE</code> 안전 기록 및 외부 악성 도메인 사전 차단 검증</td></tr>
<tr><td nowrap><b>한계</b></td><td>원본 클립 255개를 증강해 학습해 다양한 조명·카메라 각도 환경에서는 일반화 성능 검증이 추가로 필요 · 다중 인원 동시 추적 시 장시간 영상 처리 부하 최적화 여지 존재</td></tr>
</table>
</details>

<br/>

<a href="https://github.com/sonsw4010-cmyk/fastapi_resnet18"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/project-beans-dark.svg"/><img src="assets/d3eed7cb/project-beans-light.svg" width="100%" alt="02 FastAPI ResNet-18 동기·비동기 AI 서빙: 콩잎 질병 3클래스 분류 모델 서빙 및 성능 벤치마크 (비동기 HTTP 응답 80.95% 단축, GPU 추론 22.15 ms)"/></picture></a>

콩잎 질병 분류 모델 서빙 · 비동기 큐로 요청 접수 응답 <b>210 ms → 40 ms</b>

<a href="https://github.com/sonsw4010-cmyk/fastapi_resnet18"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/btn-github-dark.svg"/><img src="assets/d3eed7cb/btn-github-light.svg" height="36" alt="GitHub Repo"/></picture></a>

<details>
<summary><b>자세히 보기</b></summary>
<br/>
<table>
<tr><td width="80" nowrap><b>역할</b></td><td><b>단독 구현 · 비동기 서빙 최적화 &amp; 벤치마크</b> (ResNet-18 파인튜닝, 동기/비동기 이중 아키텍처, 지연 시간 실측 및 기술 보고서 8종)</td></tr>
<tr><td nowrap><b>문제</b></td><td>이미지 추론 API에서 동기 요청 대기와 비동기 큐 처리·Redis 캐싱 간 응답 지연 트레이드오프를 실측으로 검증하고 문서화</td></tr>
<tr><td nowrap><b>한 일</b></td><td><code>ResNet-18</code> Head-only Fine-tuning(콩잎 3클래스: 정상 · 각진잎반점병 · 녹병, Train 1,034 / Val 133) · <b>FastAPI</b> 동기(<code>/vision/sync/</code>) 및 <b>Celery + Redis + PostgreSQL</b> 비동기(<code>/vision/async/</code>, <code>image_jobs</code> 이력 저장) 엔드포인트 구현 · 캐시가 없는 조건에서 동기·비동기 각 5회 지연 시간 측정 및 아키텍처·API·성능·테스트 보고서 8종 작성</td></tr>
<tr><td nowrap><b>결과</b></td><td>Validation 정확도 <b>76.7%</b> · 비동기 접수 시 HTTP 응답 중앙값 <b>210 ms → 40 ms (80.95% 단축)</b> (단, GPU 가속 환경에서는 동기 38.5 ms · 비동기 접수 51 ms로 이점 없음) · RTX 3060 GPU 가속 시 순수 추론 <b>22.15 ms</b> (워커 18.71 ms) · 동기/비동기 및 캐시 HIT/MISS 동작, DB 이력 정합성 및 <b>GitHub Actions CI(<code>pytest</code>) 자동 검증</b></td></tr>
<tr><td nowrap><b>한계</b></td><td>Head-only 3 Epoch 기준선 학습이라 백본 미세조정(Full Fine-tuning) 시 정확도 개선 여지 존재 · 단일 워커(<code>concurrency=1</code>) 환경 기준 측정으로 다중 워커 부하 테스트 미실시</td></tr>
</table>
</details>

<br/>

<a href="https://github.com/sonsw4010-cmyk/subject11_synthetic_data"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/project-synthetic-dark.svg"/><img src="assets/d3eed7cb/project-synthetic-light.svg" width="100%" alt="03 Synthetic Data & Generative Lab: Augmentation · VAE · GAN · WGAN-GP · Diffusion 비교 및 이미지 QA · Leakage 검증"/></picture></a>

합성 이미지 5가지 기법 비교 · 품질 점검과 데이터 누수 검증 자동화

<a href="https://github.com/sonsw4010-cmyk/subject11_synthetic_data"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/btn-github-dark.svg"/><img src="assets/d3eed7cb/btn-github-light.svg" height="36" alt="GitHub Repo"/></picture></a>

<details>
<summary><b>자세히 보기</b></summary>
<br/>
<table>
<tr><td width="80" nowrap><b>역할</b></td><td><b>단독 구현 · 생성모델 비교 &amp; 데이터 품질 검증</b> (5종 합성 기법 비교 실험, 이미지 QA 자동화 및 데이터 누수 방지 스크립트)</td></tr>
<tr><td nowrap><b>문제</b></td><td>제한된 실데이터를 보완하기 위해 어떤 합성 데이터 생성 기법이 실제 학습에 적합한지 Domain Gap과 데이터 누수 관점에서 검증</td></tr>
<tr><td nowrap><b>한 일</b></td><td>Fruits-360(<code>Apple Red 1</code>, <code>Banana 1</code>) 기준 Train/Val/Test 분할 → <b>Day 01</b>: Train Augmentation 메타데이터화 · <b>VAE</b> 복원 및 랜덤 샘플링 → <b>Day 02</b>: 동일 Train 데이터로 <b>GAN · WGAN-GP · Diffusion</b> 생성 결과 비교 · <code>06_qa_images.py</code>(이미지 QA) 및 <code>07_check_leakage.py</code>(데이터 누수 점검) 스크립트 구성</td></tr>
<tr><td nowrap><b>결과</b></td><td>Day 01 증강 <b>838장 QA 100% PASS · Leakage 0건</b> 검증 · Day 02 Apple(<b>38/40 PASS</b>)·Banana(<b>37/39 PASS</b>) Automatic QA로 동일 Prompt+Seed 중복(각 2건) 자동 탐지 및 5종 생성기법 비교·Human QA 선별 기준 수립</td></tr>
<tr><td nowrap><b>한계</b></td><td>단일 과일 클래스(소규모 해상도) 중심 실험이라 복합 배경이나 산업 현장 이미지에 대한 다운스트림 분류 성능 비교는 미진행</td></tr>
</table>
</details>

<br/>

## 🤝 Team Projects & More

<a href="https://github.com/ariuck/group_3"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/other-kimchi-dark.svg"/><img src="assets/d3eed7cb/other-kimchi-light.svg" width="49%" alt="조각김치(배추) 이물검출 시스템 (팀 프로젝트 · 데이터 라벨링 · 휴먼 QA)"/></picture></a> <a href="https://github.com/wlgptjd333/body-hero"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/other-bodyhero-dark.svg"/><img src="assets/d3eed7cb/other-bodyhero-light.svg" width="49%" alt="Body Hero 졸업작품 (팀 프로젝트 · 동작 학습 데이터 · 몬스터 디자인)"/></picture></a>

<details>
<summary><b>팀 프로젝트 상세 보기 (조각김치 이물검출 · Body Hero 졸업작품)</b></summary>
<br/>
<table>
<tr><td width="110" nowrap><b>조각김치 이물검출<br/>(3조 김치워리어)</b></td><td>제조 라인 배추 이미지의 이물을 <code>YOLO11</code>로 검출하고 <b>Django/DRF · JWT · Redis · Celery · FastAPI · PostgreSQL · Lakehouse</b> 및 <b>Docker Compose(7컨테이너) · Prometheus · Grafana · Discord 알림</b>까지 연결한 End-to-End AI 서빙 팀 프로젝트 · <b>담당</b>: <b>FastAPI 추론 서버 첫 버전과 Django 연동</b>(<a href="https://github.com/ariuck/group_3/commit/8598c3e">커밋</a>) · <b>화면 6종 첫 버전</b>(<a href="https://github.com/ariuck/group_3/commit/968551b">커밋</a>) · DB 설계 초안과 문서·코드 일치 작업(<a href="https://github.com/ariuck/group_3/pull/30">PR #30</a>) · 학습 이미지 900장 중 188장 라벨링 · <b>YOLO11 개선 실험 exp160~169</b>: P2 검출층은 기준보다 낮아 제외(0.753 → 0.724), 박스 손실 강화 마무리 학습(<a href="https://github.com/ariuck/group_3/commit/8f2cb33">커밋</a>)은 3회 평균 0.780, 3모델 앙상블 <b>0.802</b> (mAP50-95, Val 104장 기준 · Test 점수 아님)</td></tr>
<tr><td nowrap><b>Body Hero<br/>(졸업작품·논문)</b></td><td>협성대 컴퓨터공학과 학사학위 졸업논문 <i>「단일 웹캠 기반 경량 1D-CNN 동작 인식을 활용한 실시간 2D 복싱 체감형 게임의 설계 및 구현」</i> 공동저자(2026.10) · <b>담당</b>: 3인 공동 7종 동작 데이터셋(1,105개 녹화본 · 66,300프레임) 수집·학습 및 Stage 1~6 음식 테마 몬스터 6종(햄버거·콜라·감자튀김·피자·치킨·마라탕 보스) 캐릭터 디자인 · <b>팀 성과</b>: 정확도 <b>99.03%</b>(녹화 단위 홀드아웃) · <b>87–91%</b>(처음 보는 녹화 묶음, 5겹 교차검증), CPU 프레임당 <b>~11 ms</b>(30 FPS), <a href="https://github.com/wlgptjd333/body-hero/releases/tag/v1.1.0"><code>v1.1.0</code> 릴리즈</a></td></tr>
</table>
</details>

<br/>

## 🧭 How I Work

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/how-i-work-dark.svg"/><img src="assets/d3eed7cb/how-i-work-light.svg" width="100%" alt="How I Work: 01 실측과 자동 테스트로 확인 (보고서 8종 · pytest · CI) / 02 데이터 품질·누수 선점검 (QA 838/838 · Leakage 0) / 03 실패와 한계까지 코드와 일치 (exp160~166 · PR #30)"/></picture>

<br/>

## 🛠 Tech Stack

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/d3eed7cb/stack-dark.svg"/><img src="assets/d3eed7cb/stack-light.svg" width="100%" alt="AI · Vision: Python, PyTorch, YOLO11, OpenCV, scikit-learn, Hugging Face, MediaPipe / Backend · Serving: FastAPI, Django, DRF, Celery, Redis, JWT, PostgreSQL, REST API / Data · Infra: Docker Compose, Pandas, NumPy, Chart.js, pytest, Git / GitHub, Linux"/></picture>

<br/>

## 🎓 Education & Thesis

- **협성대학교 컴퓨터공학과** (학사)
- **학사학위 졸업논문 (2026.10, 공동저자)**: *「단일 웹캠 기반 경량 1D-CNN 동작 인식을 활용한 실시간 2D 복싱 체감형 게임의 설계 및 구현」* — [Body Hero](https://github.com/wlgptjd333/body-hero)
- **Contact**: [sonsw76@gmail.com](mailto:sonsw76@gmail.com)
