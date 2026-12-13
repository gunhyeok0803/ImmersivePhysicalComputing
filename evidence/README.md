# 단계별 증빙

사진과 화면 캡처는 세 곳에 있다.

- 하드웨어 사진 · 배선도 (부품 · 빵판 배선 · 방석 부착 · 아크릴판): [learning/00-setup](../learning/00-setup/hardware-setup.md)
- AI 학습 캡처 (시작 전 설명 · 힌트 문답 · 미니 프로젝트): [01-circuit-adc](../learning/01-circuit-adc/README.md) · [02-color-map](../learning/02-color-map/README.md) · [06-posture-alert](../learning/06-posture-alert/README.md)
- 그 밖의 단계: 이 폴더 (아래 표)

| 단계 | 파일 | 내용 |
|---|---|---|
| 통신 | `2026-11-29_emqx-console.jpg` | EMQX Cloud 배포 `posture-chair` 콘솔 (브로커 주소는 가림) |
| 측정 | `2026-12-06_trial3-terminal.png` | 3차 측정 중 터미널 출력: 자세 · 회차마다 0.2초 값 150개의 센서 4개 평균 · 최소 · 최대 |
| 트윈 만들기 | `2026-12-10_twin-build-room-scan.jpg` | 의자를 치우고 다시 찍은 방 스캔 (`assets/roomV2.spz`) |
| | `2026-12-10_twin-build-chair.jpg` | Blender로 만든 의자 모델 (`assets/posture-chair.glb`) |
| | `2026-12-10_twin-build-person.jpg` | 사람 모형 (`assets/posture-person-real.glb`) |
| 실제로 앉아 확인 | `2026-12-08_browser-alert.png` | 방석에 앉아 받은 브라우저 알림 (오른다리 꼬기 3분 20초) |
| | `2026-12-08_led-red.jpg` · `2026-12-08_led-green.jpg` | 의자 등받이에 붙인 보드 LED: 알림 중 빨강 · 바른 자세 초록 |
| | `2026-12-10_twin-board-good.jpg` · `2026-12-10_twin-board-right-warn.jpg` | 보드 값으로 본 트윈: 바른 자세 · 오른다리 꼬기 + 경고 (그때의 화면 배치) |
| 시연 영상 | `2026-12-13_demo-video.mp4` | 1분 7초, 왼쪽 카메라 · 오른쪽 트윈 화면 녹화를 같은 때 찍어 나란히 붙임: 바른 자세 → 왼다리 꼬기 → 10초 뒤 경고 · 브라우저 알림 → 걸터앉기 → 바른 자세로 돌아옴 알림 → 자리 비움 (알림 시간 시연 10초) |
| 시뮬레이션 화면 | `2026-12-12_twin-simulation.jpg` | 왼다리 꼬기 + 경고 (README 대표 이미지) |
| | `2026-12-12_twin-sim-good.jpg` · `-right-warn` · `-perch` · `-empty` | 바른 자세 · 오른다리 꼬기 + 경고 · 걸터앉기 + 경고 · 자리 비움 |
| | `2026-12-13_twin-sim-page-below.jpg` | 트윈 페이지 아래쪽: 센서 → 판정 → LED · 판정 기준값 · 알림 시간 · 센서 점검 |
| 판정 근거 | `2026-12-12_judgment-graph-page.jpg` | [판정 그래프 페이지](../learning/04-recording-distribution/judgment-viz.html) 전체 |

시뮬레이션 화면은 보드 없이 Pages 트윈(`posture-twin.html?sim`)에 1차 측정 평균값을 넣어 찍었다.
