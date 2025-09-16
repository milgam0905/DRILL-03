from pico2d import *
import math


# 캔버스 설정
open_canvas(800, 600)

# 이미지 로드
grass = load_image('grass.png')
character = load_image('character.png')

# 화면 크기와 캐릭터 위치 상수
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
MARGIN = 50


def draw_character(x, y):
    """캐릭터와 배경을 그리는 함수"""
    clear_canvas()
    grass.draw(SCREEN_WIDTH // 2, 30)
    character.draw(x, y)
    update_canvas()
    delay(0.02)


def move_rectangle():
    """사각형 운동 - 시계방향으로 화면 테두리를 따라 이동"""
    print("🔲 사각형 운동 시작")

    # 하단 좌→우
    for x in range(MARGIN, SCREEN_WIDTH - MARGIN, 8):
        draw_character(x, MARGIN)

    # 우측 하→상
    for y in range(MARGIN, SCREEN_HEIGHT - MARGIN, 8):
        draw_character(SCREEN_WIDTH - MARGIN, y)

    # 상단 우→좌
    for x in range(SCREEN_WIDTH - MARGIN, MARGIN, -8):
        draw_character(x, SCREEN_HEIGHT - MARGIN)

    # 좌측 상→하
    for y in range(SCREEN_HEIGHT - MARGIN, MARGIN, -8):
        draw_character(MARGIN, y)

    print("✅ 사각형 운동 완료")


def move_triangle():
    """삼각형 운동 - 정삼각형에 가까운 경로로 이동"""
    print("🔺 삼각형 운동 시작")

    # 삼각형의 세 꼭짓점 좌표
    bottom_left = (200, 100)
    bottom_right = (600, 100)
    top = (400, 450)

    # 하단 좌→우 (밑변)
    steps = 50
    for i in range(steps + 1):
        t = i / steps
        x = bottom_left[0] + t * (bottom_right[0] - bottom_left[0])
        y = bottom_left[1] + t * (bottom_right[1] - bottom_left[1])
        draw_character(x, y)

    # 우하→상 (오른쪽 변)
    for i in range(steps + 1):
        t = i / steps
        x = bottom_right[0] + t * (top[0] - bottom_right[0])
        y = bottom_right[1] + t * (top[1] - bottom_right[1])
        draw_character(x, y)

    # 상→좌하 (왼쪽 변)
    for i in range(steps + 1):
        t = i / steps
        x = top[0] + t * (bottom_left[0] - top[0])
        y = top[1] + t * (bottom_left[1] - top[1])
        draw_character(x, y)

    print("✅ 삼각형 운동 완료")


def move_circle():
    """원운동 - 화면 중앙을 중심으로 원형 경로 이동"""
    print("🔵 원운동 시작")

    center_x = SCREEN_WIDTH // 2
    center_y = SCREEN_HEIGHT // 2
    radius = 180

    # 0도부터 360도까지 원형 이동
    for angle in range(0, 360, 4):
        radian = math.radians(angle)
        x = center_x + radius * math.cos(radian)
        y = center_y + radius * math.sin(radian)
        draw_character(x, y)

    print("✅ 원운동 완료")


def main():
    """메인 실행 함수 - 세 가지 운동을 무한 반복"""
    print("🎮 캐릭터 운동 시뮬레이션 시작!")
    print("📝 실행 순서: 사각형 → 삼각형 → 원형 (무한 반복)")
    print("⏹️  종료하려면 Ctrl + C를 누르세요")
    print("-" * 50)

    cycle_count = 0

    try:
        while True:
            cycle_count += 1
            print(f"\n🔄 {cycle_count}번째 사이클 시작")

            # 사각형 운동
            move_rectangle()
            delay(0.5)  # 잠시 대기

            # 삼각형 운동
            move_triangle()
            delay(0.5)  # 잠시 대기

            # 원운동
            move_circle()
            delay(0.5)  # 잠시 대기

            print(f"✨ {cycle_count}번째 사이클 완료")

    except KeyboardInterrupt:
        print(f"\n\n🛑 프로그램이 종료되었습니다.")
        print(f"📊 총 {cycle_count}번의 사이클을 완료했습니다.")

    finally:
        close_canvas()


if __name__ == "__main__":
    main()
