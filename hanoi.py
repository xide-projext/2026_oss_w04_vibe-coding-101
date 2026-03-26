import curses
import time
import sys


def solve_hanoi(n, source, target, auxiliary, moves):
    """재귀적으로 하노이탑 이동 순서를 계산한다."""
    if n == 1:
        moves.append((source, target, 1))
        return
    solve_hanoi(n - 1, source, auxiliary, target, moves)
    moves.append((source, target, n))
    solve_hanoi(n - 1, auxiliary, target, source, moves)


def draw_tower(stdscr, pegs, n, move_count, total_moves, msg, speed):
    """현재 기둥 상태를 터미널에 그린다."""
    stdscr.clear()
    h, w = stdscr.getmaxyx()

    peg_names = ["A", "B", "C"]
    max_disk_width = 2 * n + 1
    peg_spacing = max_disk_width + 4
    total_width = peg_spacing * 3
    start_x = max((w - total_width) // 2, 0)

    # 제목
    title = "🗼 하노이탑 (Tower of Hanoi)"
    stdscr.addstr(0, max((w - len(title)) // 2, 0), title, curses.A_BOLD)

    info = f"원판: {n}개  |  이동: {move_count}/{total_moves}  |  속도: {speed:.1f}초"
    stdscr.addstr(1, max((w - len(info)) // 2, 0), info)

    base_y = n + 4

    # 각 기둥 그리기
    for peg_idx in range(3):
        cx = start_x + peg_idx * peg_spacing + peg_spacing // 2

        # 기둥 이름
        name = peg_names[peg_idx]
        if cx < w:
            stdscr.addstr(base_y + 1, cx, name, curses.A_BOLD | curses.color_pair(4))

        # 기둥 막대
        for row in range(n):
            y = base_y - row
            if 0 <= y < h and 0 <= cx < w:
                stdscr.addstr(y, cx, "│", curses.color_pair(4))

        # 바닥
        floor = "─" * (max_disk_width + 2)
        fx = cx - len(floor) // 2
        if base_y + 0 < h:
            stdscr.addstr(base_y, max(fx, 0), floor, curses.color_pair(4))

        # 원판 그리기
        disks = pegs[peg_idx]
        for i, disk in enumerate(disks):
            disk_width = 2 * disk - 1
            pad = (max_disk_width - disk_width) // 2
            disk_str = " " * pad + "█" * disk_width + " " * pad
            y = base_y - 1 - i
            dx = cx - max_disk_width // 2
            if 0 <= y < h and dx >= 0:
                color = curses.color_pair((disk % 6) + 1)
                stdscr.addstr(y, dx, disk_str, color | curses.A_BOLD)

    # 메시지
    if msg:
        my = base_y + 3
        if my < h:
            stdscr.addstr(my, max((w - len(msg)) // 2, 0), msg)

    help_text = "[q] 종료  [←/→] 속도 조절  [space] 일시정지"
    hy = base_y + 5
    if hy < h:
        stdscr.addstr(hy, max((w - len(help_text)) // 2, 0), help_text, curses.A_DIM)

    stdscr.refresh()


def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)

    # 색상 초기화
    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(1, curses.COLOR_RED, -1)
    curses.init_pair(2, curses.COLOR_GREEN, -1)
    curses.init_pair(3, curses.COLOR_YELLOW, -1)
    curses.init_pair(4, curses.COLOR_BLUE, -1)
    curses.init_pair(5, curses.COLOR_MAGENTA, -1)
    curses.init_pair(6, curses.COLOR_CYAN, -1)

    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4

    # 이동 순서 미리 계산
    moves = []
    solve_hanoi(n, 0, 2, 1, moves)
    total_moves = len(moves)

    # 초기 상태: 모든 원판이 A 기둥에
    pegs = [list(range(n, 0, -1)), [], []]

    speed = 0.5
    move_count = 0

    peg_names = ["A", "B", "C"]
    draw_tower(stdscr, pegs, n, move_count, total_moves, "스페이스바를 눌러 시작하세요!", speed)

    # 시작 대기
    while True:
        key = stdscr.getch()
        if key == ord("q"):
            return
        if key == ord(" "):
            break
        time.sleep(0.05)

    for src, dst, disk in moves:
        pegs[src].pop()
        pegs[dst].append(disk)
        move_count += 1

        msg = f"원판 {disk}: {peg_names[src]} → {peg_names[dst]}"
        draw_tower(stdscr, pegs, n, move_count, total_moves, msg, speed)

        # 속도 조절 가능한 대기
        elapsed = 0.0
        paused = False
        while elapsed < speed or paused:
            key = stdscr.getch()
            if key == ord("q"):
                return
            elif key == curses.KEY_RIGHT:
                speed = max(0.1, speed - 0.1)
                draw_tower(stdscr, pegs, n, move_count, total_moves, msg, speed)
            elif key == curses.KEY_LEFT:
                speed = min(3.0, speed + 0.1)
                draw_tower(stdscr, pegs, n, move_count, total_moves, msg, speed)
            elif key == ord(" "):
                paused = not paused
                status = "⏸ 일시정지" if paused else msg
                draw_tower(stdscr, pegs, n, move_count, total_moves, status, speed)
            time.sleep(0.05)
            if not paused:
                elapsed += 0.05

    draw_tower(stdscr, pegs, n, move_count, total_moves, "✅ 완료! 아무 키나 누르면 종료합니다.", speed)
    stdscr.nodelay(False)
    stdscr.getch()


if __name__ == "__main__":
    curses.wrapper(main)
