"""こうかとんクリッカー"""
from pathlib import Path

import pygame


# 画面と画像の設定
WIDTH, HEIGHT = 1280, 720
BIRD_CENTER = (WIDTH // 6, HEIGHT // 2)
BIRD_SIZE = (200, 200)
FIG_DIR = Path(__file__).resolve().parent / "fig"
FONT_NAMES = "meiryo,yugothic,msgothic,hiraginosans,hiraginokakugothicpro,notosanscjkjp"
TEXT_COLOR = (40, 30, 20)

# ゲームの設定
CLICK_POINT = 1
GOAL_KP = 200

# ミニゲーム用フィールドの設定
FIELD_RECT = pygame.Rect(360, 100, 560, 520)

# 追加機能の設定
GAMES = [
    {"name": "追加機能1", "price": 10},
    {"name": "追加機能2", "price": 20},
    {"name": "追加機能3", "price": 30},
    {"name": "追加機能4", "price": 40},
]


# 迷路の設定
BLOCK_SIZE = 40  # ブロックの大きさ

MAZE_MAP = [
    "##############",
    "#.....##.....#",
    "#.###.##.###.#",
    "#............#",
    "###.#.##.#.###",
    "#...#....#...#",
    "#.###.##.###.#",
    "#...#....#...#",
    "###.#.##.#.###",
    "#............#",
    "#.###.##.###.#",
    "#.....##.....#",
    "##############",
]


def load_bird():
    """こうかとん画像を指定サイズに収まるように読み込む"""
    image = pygame.image.load(FIG_DIR / "koukaton.png").convert_alpha()
    rect = image.get_rect().fit(pygame.Rect((0, 0), BIRD_SIZE))
    return pygame.transform.smoothscale(image, rect.size)


def create_maze() -> pygame.Surface:
    """
    迷路のマップを作成する
    引数：なし
    戻り値：迷路のSurface
    """
    maze = pygame.Surface(FIELD_RECT.size, pygame.SRCALPHA)

    # 岩の画像の読み込み
    rock = pygame.image.load(FIG_DIR / "rock.png").convert_alpha()
    rock = pygame.transform.smoothscale(rock, (BLOCK_SIZE, BLOCK_SIZE))

    # マップに従って岩を配置する
    for y, row in enumerate(MAZE_MAP):
        for x, tile in enumerate(row):
            if tile == "#":
                maze.blit(rock, (x * BLOCK_SIZE, y * BLOCK_SIZE))

    return maze


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("こうかとんクリッカー")
    font = pygame.font.SysFont(FONT_NAMES, 20)
    clock = pygame.time.Clock()

    # こうかとんの読み込み
    bird = load_bird()
    bird_rect = bird.get_rect(center=BIRD_CENTER)

    # 背景画像の読み込み
    bg = pygame.image.load(FIG_DIR / "pg_bg.jpg").convert()
    bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

    # ミニゲーム用フィールドの作成
    field = pygame.Surface(FIELD_RECT.size)
    field_bg = pygame.image.load(FIG_DIR / "field.jpg").convert()
    field_bg = pygame.transform.scale(field_bg, FIELD_RECT.size)

    # 迷路の作成
    maze = create_maze()

    # 追加機能選択ボタンの作成
    buttons = [
        pygame.Rect(960, 100 + i * 100, 290, 80)
        for i in range(len(GAMES))
    ]

    # ボタン画像の読み込み
    button_img = pygame.image.load(FIG_DIR / "rock_button.jpg").convert()
    button_img = pygame.transform.scale(button_img, (290, 80))

    # ゲームデータの初期化
    play_kp = 0
    clear_kp = 0
    selected_game = None
    running = True

    while running:
        # イベント処理
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                # こうかとんのクリック判定
                if bird_rect.collidepoint(event.pos):
                    play_kp += CLICK_POINT

                # 追加機能の選択判定
                for i, button in enumerate(buttons):
                    if button.collidepoint(event.pos):
                        selected_game = i

        # 背景とこうかとんの描画
        screen.blit(bg, (0, 0))
        screen.blit(bird, bird_rect)

        # プレイ用KPの描画
        text = font.render(
            f"プレイ用KP：{play_kp:,}", True, TEXT_COLOR
        )
        screen.blit(text, text.get_rect(center=(WIDTH // 6, 100)))

        # クリア用KPの描画
        text = font.render(
            f"クリア用KP：{clear_kp:,} / {GOAL_KP}", True, TEXT_COLOR
        )
        screen.blit(text, text.get_rect(center=(WIDTH // 6, 140)))

        # ミニゲーム用フィールドの描画
        field.blit(field_bg, (0, 0))

        # 選択中の追加機能
        if selected_game == 0:
            pass  # 追加機能1

        elif selected_game == 1:
            pass  # 追加機能2

        elif selected_game == 2:
            field.blit(maze, (0, 0))

        elif selected_game == 3:
            pass  # 追加機能4

        screen.blit(field, FIELD_RECT)

        # 追加機能選択ボタンの描画
        for i, (game, button) in enumerate(zip(GAMES, buttons)):

            # ボタン画像の描画
            screen.blit(button_img, button)

            # 選択中のボタンに枠線を描画
            if selected_game == i:
                pygame.draw.rect(screen, (255, 215, 0), button, 3)

            # ボタン内の文字の描画
            name = font.render(game["name"], True, (255, 255, 255))
            price = font.render(
                f'必要KP：{game["price"]}', True, (255, 255, 255)
            )

            screen.blit(name, (button.x + 10, button.y + 10))
            screen.blit(price, (button.x + 10, button.y + 40))

        # クリア判定
        if clear_kp >= GOAL_KP:
            pass  # クリア判定・クリア画面担当

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()