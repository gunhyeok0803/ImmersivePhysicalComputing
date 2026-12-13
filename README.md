# 자세 습관 알림 의자

실감피지컬컴퓨팅 2026-2 텀프로젝트

![의자 트윈 (시뮬레이션): 왼다리 꼬기가 이어져 경고가 뜬 화면](evidence/2026-12-12_twin-simulation.jpg)

- 트윈: https://gunhyeok0803.github.io/ImmersivePhysicalComputing/posture-twin.html (보드 없이: 주소 끝에 `?sim`)
- 시연 영상: [Google Drive](https://drive.google.com/file/d/1eRAjy2zmMjWZeukHQhuoxbjJ5HKoX5hJ/view), [저장소 사본](evidence/2026-12-13_demo-video.mp4)
- ESP32 소스: [`esp32/main.py`](esp32/main.py)

## 1. 무엇을 만들었나

앉으면 습관처럼 다리를 꼬거나 의자 끝에 걸터앉고, 그 자세 때문에 허리가 자주 아팠다.
그 자세를 하는 순간에는 스스로 모르기 때문에, 내 방 책상 의자를 트윈으로 만들어 의자가 대신 판정하고 알려 주게 했다.
트윈은 직접 스캔한 내 방 안의 실제 의자 자리에 의자 모델을 놓은 화면이다.
방석 네 곳에 압력센서 FSR406을 붙여 ESP32-S3가 0.2초마다 값을 MQTT로 보내고, 웹 트윈이 바른 자세, 왼다리 꼬기, 오른다리 꼬기, 걸터앉기, 자리 비움을 판정해 압력 색과 사람 모형, LED 색으로 보여 준다.

## 2. 실생활 유용 기능

다리를 꼬거나 걸터앉은 채 오래 있으면 알려 줘서, 자세를 계속 신경 쓰지 않아도 바로잡을 수 있다.

나쁜 자세가 3분 이어지면 화면 경고, 브라우저 알림, LED 빨강으로 알리고, 바른 자세로 돌아오면 한 번 더 알린다 (시연용 10초).

## 3. 사용법

**보드 없이:** `posture-twin.html?sim`에서 자세 버튼을 누른다 (실제 측정 평균값).

**실물:** 센서마다 `3.3V → FSR406 → GPIO → 1kΩ → GND`, 핀은 왼 허벅지 1, 오른 허벅지 7, 왼 엉덩이 3, 오른 엉덩이 5. 방석 아랫면에 붙이고 아크릴판을 받친다 ([사진](evidence/2026-12-04_hw-4-sandwich.jpg)).

1. `esp32/secrets.py`에 Wi-Fi와 EMQX 계정을 적는다 (git 제외).
2. 보드에 올린다:
   ```powershell
   mpremote connect COM4 mip install umqtt.simple
   mpremote connect COM4 fs cp esp32/secrets.py :secrets.py
   mpremote connect COM4 fs cp esp32/main.py :main.py
   mpremote connect COM4 reset
   ```
3. 트윈 맨 아래 **연결**에서 클라우드 계정(제출란에 적음)과 ID `seogh`로 연결한다.
4. **센서 점검**으로 네 곳을 눌러 확인한 뒤 앉는다.

## 4. 구조

| 파일 | 역할 |
|---|---|
| `posture-twin.html`, `mqtt-broker.js` | 트윈: 압력 색, 판정, 알림, 센서 점검, 시뮬레이션 |
| `esp32/main.py` | 센서 → MQTT, 자세와 알림 → LED, 끊기면 다시 연결 |
| `learning/` | 학습 노트, 측정 CSV, 기준값을 계산한 스크립트, [판정 그래프](learning/04-recording-distribution/judgment-viz.html) |
| `assets/` | 방 스캔 `roomV2.spz` (직접 촬영), 의자 `posture-chair.glb` (Blender, 원본 `source/`와 `scripts/`), 사람 모형 `posture-person-real.glb` (Claude Code가 Blender로) |
| `index.html` | 과제 목록 첫 페이지 |

**MQTT** `khu/pcomp/seogh/…`: `sensor` 보드 → 트윈, `posture`와 `alert` 트윈 → 보드 (LED)

**판정** 0.2초마다 센서값 4개를 받아 위에서부터 차례로 본다.

| 판정 | 조건 |
|---|---|
| 자리 비움 | 가장 센 센서 < 2304 |
| 왼다리 꼬기 | 허벅지 중 왼쪽 비중 < 36% |
| 오른다리 꼬기 | 허벅지 중 오른쪽 비중 < 39% |
| 걸터앉기 | 전체 중 허벅지 비중 > 66% |
| 바른 자세 | 그 밖 |

- 기준값은 1차 측정에서 두 자세의 가장 가까운 두 값을 더해 2로 나눈 값이다. 기준에 쓰지 않은 2, 3차 4,500개 중 1개를 틀렸다.
- 잠깐 고쳐 앉는 것은 넘기도록, 같은 판정이 5초 이어져야 자세가 바뀐다 (한 자세로 앉은 측정에서 다른 판정은 길어도 4.2초).

## 5. 알려진 한계와 팀원 보완

- 기준값은 내 몸과 내 의자로 잰 값이라 다른 사람의 자세는 알지 못한다.
- 다리를 살짝 꼬면 바른 자세로 판정된다. 압력만으로는 못 잡아서 자이로 센서를 더하는 것이 다음 과제다 (팀원 2차 피드백).
- 앉을 때마다 보드 전원, 핫스팟, 트윈 탭을 켜야 측정된다. 판정과 알림은 트윈 탭에서 계산해서 탭을 닫으면 멈춘다.
- 빠진 센서와 안 눌린 센서는 둘 다 0 가까이라 못 가린다. 앉기 전 센서 점검으로 확인한다.
- 팀원 피드백 반영: 센서값 대신 비율로 판정 (1차, 내 측정에선 틀린 판정 38 → 39개로 같음), 자세가 바뀌는 시간 10초 → 5초, 시간 글씨 키우기, LED 칸을 자세 버튼에 합침 (2차).
- 안 함: 분류 모델은 1차로 학습한 결정 트리가 2, 3차 4,500개 중 715개를 틀려 비율 규칙을 유지했다. 초기 캘리브레이션, 비선형 보정, 히스테리시스 측정, 미니 브레드보드 교체도 하지 않았다.

## 6. 생성형 AI 사용 내역

- **Claude Code**: 학습 튜터, 보드와 트윈 코드 작성, 측정 정리, 3D 모델 생성(Blender). 지침은 [`CLAUDE.md`](CLAUDE.md) (바뀐 규칙은 10절), 배운 과정은 [`learning/`](learning/README.md). 저항, 기준값, 센서 점검 값은 내가 재서 정했다.
- **ChatGPT**: 코드 리뷰.
