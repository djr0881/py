"""
クック諸島の国旗 / Flag of the Cook Islands

構成:
  - 青い背景
  - 左上にユニオンジャック（英国国旗）
  - 右半分に15個の金星（円形配置）
    ※15個の星はクック諸島の15島を表す
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Polygon


# --- 色定数 ---
BLUE  = '#012169'   # ロイヤルブルー（Pantone 280）
WHITE = '#FFFFFF'
RED   = '#C8102E'   # ユニオンジャックの赤（Pantone 186）
GOLD  = '#FFD700'   # 星の金色（Pantone 116）


def draw_star(ax, cx, cy, outer_r, inner_r=None, color=GOLD, zorder=10):
    """5点星を描く。"""
    if inner_r is None:
        inner_r = outer_r * 0.382  # 正五芒星の内外半径比
    angles = np.linspace(-np.pi / 2, -np.pi / 2 + 2 * np.pi, 10, endpoint=False)
    radii = np.tile([outer_r, inner_r], 5)
    x = cx + radii * np.cos(angles)
    y = cy + radii * np.sin(angles)
    ax.add_patch(Polygon(list(zip(x, y)), facecolor=color, edgecolor=None, zorder=zorder))


def draw_union_jack(ax, x0, y0, w, h):
    """
    ユニオンジャック（英国国旗）を描く。
    左下が (x0, y0)、幅 w、高さ h の矩形内に描く。
    """
    cx = x0 + w / 2
    cy = y0 + h / 2
    diag = np.hypot(w, h)

    # 1. 青背景
    ax.add_patch(mpatches.Rectangle((x0, y0), w, h, facecolor=BLUE, zorder=1))

    # ---- サルタイア（斜め十字）を描くヘルパー ----
    def saltire_strip(x_start, y_start, x_end, y_end, normal, half_width, color, zorder):
        n = np.array(normal)
        pts = np.array([
            [x_start + n[0] * half_width, y_start + n[1] * half_width],
            [x_start - n[0] * half_width, y_start - n[1] * half_width],
            [x_end   - n[0] * half_width, y_end   - n[1] * half_width],
            [x_end   + n[0] * half_width, y_end   + n[1] * half_width],
        ])
        ax.add_patch(Polygon(pts, facecolor=color, edgecolor=None, zorder=zorder))

    # 各対角線の法線ベクトル（単位ベクトル）
    # bl→tr（左下→右上）: 法線 = (-h, w)/diag
    # tl→br（左上→右下）: 法線 = ( h, w)/diag
    n_bl_tr = np.array([-h,  w]) / diag
    n_tl_br = np.array([ h,  w]) / diag

    # 2. 白い聖アンドリュー十字（幅 h/5）
    white_hw = h / 10  # 半幅
    saltire_strip(x0, y0,   x0+w, y0+h, n_bl_tr, white_hw, WHITE, zorder=2)
    saltire_strip(x0, y0+h, x0+w, y0,   n_tl_br, white_hw, WHITE, zorder=2)

    # 3. 赤い聖パトリック十字（幅 h/10）
    red_hw = h / 20  # 半幅
    saltire_strip(x0, y0,   x0+w, y0+h, n_bl_tr, red_hw, RED, zorder=3)
    saltire_strip(x0, y0+h, x0+w, y0,   n_tl_br, red_hw, RED, zorder=3)

    # 4. 白い縁取り（聖ジョージ十字のフィンブリエーション）
    cw   = h / 5   # 十字の腕の幅
    fimb = h / 30  # 縁取り幅
    ax.add_patch(mpatches.Rectangle(
        (x0, cy - cw/2 - fimb), w, cw + 2*fimb, facecolor=WHITE, zorder=4))
    ax.add_patch(mpatches.Rectangle(
        (cx - cw/2 - fimb, y0), cw + 2*fimb, h, facecolor=WHITE, zorder=4))

    # 5. 赤い聖ジョージ十字
    ax.add_patch(mpatches.Rectangle(
        (x0, cy - cw/2), w, cw, facecolor=RED, zorder=5))
    ax.add_patch(mpatches.Rectangle(
        (cx - cw/2, y0), cw, h, facecolor=RED, zorder=5))


def draw_cook_islands_flag(ax):
    """クック諸島の国旗全体を描く。座標系: 幅2 × 高さ1。"""
    W, H = 2.0, 1.0

    # 青背景（全体）
    ax.add_patch(mpatches.Rectangle((0, 0), W, H, facecolor=BLUE, zorder=0))

    # ユニオンジャック（左上四半部: 幅1 × 高さ0.5）
    draw_union_jack(ax, x0=0, y0=H / 2, w=W / 2, h=H / 2)

    # 15個の金星（右半分の中央に円形配置）
    star_cx    = W * 3 / 4   # x中心 = 右半分の中心
    star_cy    = H / 2       # y中心 = 旗の中央
    circle_r   = H * 0.32    # 星を並べる円の半径
    star_r     = H * 0.043   # 各星の外径

    for i in range(15):
        angle = 2 * np.pi * i / 15 - np.pi / 2   # 12時方向から時計回り
        sx = star_cx + circle_r * np.cos(angle)
        sy = star_cy + circle_r * np.sin(angle)
        draw_star(ax, sx, sy, outer_r=star_r)


def main():
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor('white')

    draw_cook_islands_flag(ax)

    ax.set_title(
        'Flag of the Cook Islands',
        fontsize=14, pad=12
    )

    plt.tight_layout()
    plt.savefig('cook_islands_flag.png', dpi=150, bbox_inches='tight',
                facecolor='white')
    print("cook_islands_flag.png を保存しました。")
    plt.show()


if __name__ == '__main__':
    main()
