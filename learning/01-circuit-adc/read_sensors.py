# 압력센서 4개 값을 0.2초마다 출력한다 (0~4095).
# 실행 (저장소 폴더에서): mpremote run learning/01-circuit-adc/read_sensors.py   (멈춤: Ctrl+C)
# 보드에 저장하지 않고 RAM에서만 실행하므로 보드의 main.py는 그대로다.
from machine import ADC, Pin
import time

PINS = [7, 1, 3, 5]   # 출력 칸 1~4 = 오른 허벅지 · 왼 허벅지 · 왼 엉덩이 · 오른 엉덩이 (esp32/main.py와 앞 두 칸이 반대)
PERIOD_S = 0.2  # 보드가 MQTT로 보내는 주기와 같게

adcs = []
for pin in PINS:
    adc = ADC(Pin(pin))
    adc.atten(ADC.ATTN_11DB)  # 읽을 수 있는 전압 범위를 0~약 3.1V로 넓힌다
    adcs.append(adc)

print("   1    2    3    4   (0~4095)")
while True:
    values = [adc.read() for adc in adcs]
    print("{:4d} {:4d} {:4d} {:4d}".format(*values))
    time.sleep(PERIOD_S)
