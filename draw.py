#!/usr/bin/env python3
"""Draw the friendly-robot-baking-bread cartoon for the make.fun image bounty.

A tiny earnest kitchen robot, dusted head to toe in flour, proudly
holds up a hilariously lopsided loaf of sourdough with both arms.
Pure PIL, fully deterministic: the random generator is seeded, so
every run writes the same entry.png (1024x1024, well under 1 MiB).
Scene order and every drawing call are fixed; only the helper
decomposition differs from the first draft.
"""

import random

from PIL import Image, ImageDraw

CANVAS = (1024, 1024)
SEED = 7
OUTPUT = "entry.png"

PALETTE = {
    "wall": "#e8e2d5",
    "tile_grout": "#c9c2b2",
    "tile": "#f2ede1",
    "floor": "#a97c50",
    "floor_dark": "#7d5a38",
    "plank": "#8f683f",
    "counter": "#6b4f35",
    "counter_top": "#8a6a45",
    "cabinet": "#7a4a2b",
    "cabinet_dark": "#5e3820",
    "metal": "#9fb3c8",
    "metal_dark": "#6e8299",
    "metal_light": "#c7d6e6",
    "screen": "#1d2733",
    "screen_face": "#ffd54a",
    "screen_smile": "#ff8a3d",
    "hazard": "#f2c14e",
    "hazard_dark": "#b8860b",
    "crust": "#c07a2e",
    "crust_dark": "#9c5d20",
    "crumb": "#e8b96a",
    "flour": "#fbf8f1",
    "flour_shadow": "#ddd6c9",
    "bowl": "#4a6fa5",
    "bowl_dark": "#35537c",
    "sack": "#d9c39a",
    "sack_dark": "#b49a6d",
    "wood": "#9c6b40",
    "ink": "#2b2118",
    "steam": "#ffffff",
}

# Loaf outline: one huge bulging dome on the left, a drooping tail.
LOAF_OUTLINE = [
    (330, 560), (330, 480), (360, 420), (430, 390), (520, 385),
    (610, 400), (680, 440), (720, 500), (710, 560), (660, 600),
    (560, 615), (440, 610), (360, 595),
]
# Crooked score slashes, as a beginner would cut them.
SCORE_CUTS = [
    ((420, 420), (470, 490)),
    ((500, 405), (545, 480)),
    ((580, 415), (615, 485)),
]
# Steam curl origins above the fresh loaf.
STEAM_ORIGINS = ((430, 360), (540, 345), (640, 375))
# Airborne flour puffs kicked up while lifting the loaf.
FLUR_PUFFS = ((300, 500, 26), (330, 540, 18), (760, 520, 24), (790, 560, 16))
# Crumb avalanche spilling off the droopy end.
CRUMB_FALL = ((700, 590), (730, 610), (760, 600), (690, 625))
# Countertop flour spill patches.
SPILL_PATCHES = ((430, 768), (640, 772), (770, 766))
# Chest panel indicator lights, left to right.
PANEL_LIGHTS = ("screen_face", "screen_smile", "hazard")


def _c(name: str) -> str:
    """Look up one named colour from the scene palette."""
    return PALETTE[name]


def draw_room(canvas: ImageDraw.ImageDraw) -> None:
    """Tiled kitchen wall, wooden floor, cabinets and countertop."""
    canvas.rectangle([0, 0, 1024, 780], fill=_c("wall"))
    _tile_grid(canvas)
    _cabinets_and_floor(canvas)
    # Countertop slab the robot stands on.
    canvas.rectangle([0, 760, 1024, 790], fill=_c("counter_top"))
    canvas.rectangle([0, 786, 1024, 832], fill=_c("counter"))


def _tile_grid(canvas: ImageDraw.ImageDraw) -> None:
    """Wall tile grout lines, horizontal first, then vertical."""
    for y in range(0, 780, 130):
        canvas.line([0, y, 1024, y], fill=_c("tile_grout"), width=3)
    for x in range(0, 1024, 170):
        canvas.line([x, 0, x, 780], fill=_c("tile_grout"), width=3)


def _cabinets_and_floor(canvas: ImageDraw.ImageDraw) -> None:
    """Cabinet doors, the visible floor band and plank seams."""
    for x0 in (0, 342, 684):
        canvas.rectangle([x0, 830, x0 + 342, 1024], fill=_c("cabinet"))
        canvas.rectangle([x0 + 12, 848, x0 + 330, 1008], fill=_c("cabinet_dark"))
        canvas.rectangle([x0 + 160, 920, x0 + 182, 940], fill=_c("hazard"))
    canvas.rectangle([0, 780, 1024, 830], fill=_c("floor"))
    for x in range(0, 1024, 128):
        canvas.line([x, 780, x - 40, 830], fill=_c("plank"), width=3)
    canvas.rectangle([0, 780, 1024, 792], fill=_c("floor_dark"))


def _flour_speckle(
    canvas: ImageDraw.ImageDraw, rng: random.Random, x_lo: int, x_hi: int, y_lo: int, y_hi: int, count: int
) -> None:
    """Seeded white flour dust over a rectangle (rng order is significant)."""
    for _ in range(count):
        x = rng.randint(x_lo, x_hi)
        y = rng.randint(y_lo, y_hi)
        r = rng.randint(1, 4)
        canvas.ellipse([x - r, y - r, x + r, y + r], fill=_c("flour"))


def draw_props(canvas: ImageDraw.ImageDraw, rng: random.Random) -> None:
    """Mixing bowl, flour sack, rolling pin and flour spills on the counter."""
    _flour_sack(canvas)
    _mixing_bowl(canvas)
    _rolling_pin(canvas)
    _spill_patches(canvas)
    _flour_speckle(canvas, rng, 0, 1024, 755, 785, 60)


def _flour_sack(canvas: ImageDraw.ImageDraw) -> None:
    """Flour sack on the right of the counter, stencilled FLOUR."""
    canvas.polygon(
        [
            (860, 760), (880, 600), (920, 570), (990, 600),
            (1000, 760),
        ],
        fill=_c("sack"), outline=_c("sack_dark"), width=3,
    )
    canvas.line([880, 640, 1000, 640], fill=_c("sack_dark"), width=3)
    canvas.line([890, 700, 995, 700], fill=_c("sack_dark"), width=3)
    canvas.text((905, 700), "FLOUR", fill=_c("ink"))


def _mixing_bowl(canvas: ImageDraw.ImageDraw) -> None:
    """Mixing bowl with a flour heap on the left of the counter."""
    canvas.pieslice([90, 640, 300, 760], start=0, end=180, fill=_c("bowl"), outline=_c("bowl_dark"), width=4)
    canvas.ellipse([90, 632, 300, 660], fill=_c("flour"), outline=_c("bowl_dark"), width=4)


def _rolling_pin(canvas: ImageDraw.ImageDraw) -> None:
    """Rolling pin lying diagonally in front of the bowl."""
    canvas.polygon(
        [
            (330, 735), (540, 700), (548, 726), (338, 761),
        ],
        fill=_c("wood"), outline=_c("ink"), width=2,
    )
    for hx in (345, 535):
        canvas.ellipse([hx - 12, 724, hx + 12, 748], fill=_c("wood"), outline=_c("ink"), width=2)


def _spill_patches(canvas: ImageDraw.ImageDraw) -> None:
    """Flour spill patches on the countertop."""
    for cx, cy in SPILL_PATCHES:
        canvas.ellipse([cx - 55, cy - 9, cx + 55, cy + 9], fill=_c("flour"))
        canvas.ellipse([cx - 30, cy - 5, cx + 30, cy + 5], fill=_c("flour_shadow"))


def _draw_antenna(canvas: ImageDraw.ImageDraw, hx: int, hy: int) -> None:
    """Antenna mast with a flour-dusted warning bulb on the head."""
    canvas.line([hx, hy - 120, hx, hy - 165], fill=_c("metal_dark"), width=8)
    canvas.ellipse([hx - 16, hy - 185, hx + 16, hy - 153], fill=_c("hazard"), outline=_c("hazard_dark"), width=3)


def _draw_screen_face(canvas: ImageDraw.ImageDraw, hx: int, hy: int) -> None:
    """Glowing screen face: earnest proud smile, eyes up at the loaf."""
    canvas.rounded_rectangle(
        [hx - 88, hy - 105, hx + 88, hy + 28], radius=18, fill=_c("screen")
    )
    for ex in (hx - 42, hx + 42):
        canvas.ellipse([ex - 15, hy - 82, ex + 15, hy - 52], fill=_c("screen_face"))
        canvas.ellipse([ex + 2, hy - 80, ex + 13, hy - 69], fill=_c("ink"))
    canvas.arc([hx - 34, hy - 38, hx + 34, hy + 6], start=10, end=170, fill=_c("screen_smile"), width=7)
    for sign in (-1, 1):
        canvas.ellipse(
            [hx + sign * 68 - 10, hy - 44, hx + sign * 68 + 10, hy - 26],
            fill=_c("screen_smile"),
        )


def _draw_head(canvas: ImageDraw.ImageDraw, hx: int, hy: int) -> None:
    """Robot head: metal shell, friendly glowing screen face, antenna."""
    _draw_antenna(canvas, hx, hy)
    canvas.rounded_rectangle(
        [hx - 115, hy - 120, hx + 115, hy + 85], radius=26, fill=_c("metal"), outline=_c("metal_dark"), width=5
    )
    canvas.rectangle([hx - 115, hy - 20, hx + 115, hy + 10], fill=_c("metal_dark"))
    for sign in (-1, 1):
        canvas.ellipse(
            [hx + sign * 128 - 16, hy - 42, hx + sign * 128 + 16, hy - 10],
            fill=_c("metal_light"), outline=_c("metal_dark"), width=3,
        )
    _draw_screen_face(canvas, hx, hy)
    # Neck coupling.
    canvas.rectangle([hx - 30, hy + 85, hx + 30, hy + 115], fill=_c("metal_dark"))


def _draw_chest_panel(canvas: ImageDraw.ImageDraw, bx: int, by: int) -> None:
    """Chest control panel with three indicator lights."""
    canvas.rounded_rectangle(
        [bx - 70, by + 168, bx + 70, by + 232], radius=10, fill=_c("screen"), outline=_c("metal_dark"), width=3
    )
    for i, col in enumerate(PANEL_LIGHTS):
        cx = bx - 40 + i * 40
        canvas.ellipse([cx - 9, by + 186, cx + 9, by + 204], fill=_c(col))
    canvas.line([bx - 50, by + 218, bx + 50, by + 218], fill=_c("metal_dark"), width=4)


def _draw_legs(canvas: ImageDraw.ImageDraw, bx: int, by: int) -> None:
    """Legs and feet standing on the countertop."""
    for sign in (-1, 1):
        canvas.rectangle([bx + sign * 70 - 20, by + 260, bx + sign * 70 + 20, by + 330], fill=_c("metal_dark"))
        canvas.rounded_rectangle(
            [bx + sign * 70 - 34, by + 330, bx + sign * 70 + 34, by + 358],
            radius=10, fill=_c("metal"), outline=_c("metal_dark"), width=3,
        )


def _draw_body(canvas: ImageDraw.ImageDraw, bx: int, by: int) -> None:
    """Robot torso: riveted metal box, hazard stripe, chest panel, legs."""
    canvas.rounded_rectangle(
        [bx - 130, by, bx + 130, by + 260], radius=20, fill=_c("metal"), outline=_c("metal_dark"), width=5
    )
    for rx, ry in ((-110, 20), (110, 20), (-110, 240), (110, 240)):
        canvas.ellipse([bx + rx - 8, by + ry - 8, bx + rx + 8, by + ry + 8], fill=_c("metal_dark"))
    # Hazard stripe across the chest.
    for i in range(-2, 3):
        x = bx - 110 + i * 55
        canvas.polygon(
            [(x, by + 118), (x + 28, by + 118), (x + 14, by + 152), (x - 14, by + 152)],
            fill=_c("hazard"),
        )
    canvas.rectangle([bx - 130, by + 118, bx + 130, by + 152], outline=_c("hazard_dark"), width=2)
    _draw_chest_panel(canvas, bx, by)
    _draw_legs(canvas, bx, by)


def _draw_arm(canvas: ImageDraw.ImageDraw, shoulder: tuple[int, int], elbow: tuple[int, int], hand: tuple[int, int]) -> None:
    """One articulated arm: upper segment, elbow joint, forearm, gripper hand."""
    canvas.line([shoulder, elbow], fill=_c("metal_dark"), width=26)
    canvas.line([elbow, hand], fill=_c("metal"), width=22)
    canvas.ellipse(
        [elbow[0] - 15, elbow[1] - 15, elbow[0] + 15, elbow[1] + 15],
        fill=_c("metal_light"), outline=_c("metal_dark"), width=3,
    )
    canvas.ellipse(
        [hand[0] - 16, hand[1] - 16, hand[0] + 16, hand[1] + 16],
        fill=_c("hazard"), outline=_c("hazard_dark"), width=3,
    )


def _draw_loaf_crust(canvas: ImageDraw.ImageDraw) -> None:
    """Loaf body: wide bulging left dome, sagging right tail."""
    canvas.polygon(
        LOAF_OUTLINE,
        fill=_c("crust"), outline=_c("crust_dark"), width=5,
    )
    # Soft, sunken underside shading.
    canvas.ellipse([380, 560, 680, 620], fill=_c("crust_dark"))


def _draw_score_slashes(canvas: ImageDraw.ImageDraw) -> None:
    """Crooked score slashes on the crust, as a beginner would cut them."""
    for p0, p1 in SCORE_CUTS:
        canvas.line([p0, p1], fill=_c("crumb"), width=10)
        canvas.line([p0, p1], fill=_c("flour"), width=4)


def _lopsided_loaf(canvas: ImageDraw.ImageDraw) -> None:
    """A hilariously lopsided sourdough: one end huge, the other drooping."""
    _draw_loaf_crust(canvas)
    _draw_score_slashes(canvas)
    # Flour dusting on top of the loaf.
    for cx, cy in ((430, 400), (520, 395), (610, 420)):
        canvas.ellipse([cx - 40, cy - 10, cx + 40, cy + 10], fill=_c("flour"))
    # A crumb avalanche spilling off the droopy end.
    for x, y in CRUMB_FALL:
        canvas.ellipse([x - 9, y - 7, x + 9, y + 7], fill=_c("crumb"), outline=_c("crust_dark"), width=2)


def _steam_curl(canvas: ImageDraw.ImageDraw, cx: int, cy: int) -> None:
    """Three concentric steam arcs rising off one point of the loaf."""
    for i in range(3):
        r = 14 + i * 10
        canvas.arc(
            [cx - r, cy - r - i * 26, cx + r, cy + r - i * 26],
            start=200, end=340, fill=_c("steam"), width=6,
        )


def _flour_puff_cloud(canvas: ImageDraw.ImageDraw) -> None:
    """Flour puff clouds the robot kicked up while lifting the loaf."""
    for cx, cy, r in FLUR_PUFFS:
        canvas.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=_c("flour"))
        canvas.ellipse([cx - r // 2, cy - r // 3, cx + r // 2, cy + r // 3], fill=_c("flour_shadow"))


def _steam_puffs(canvas: ImageDraw.ImageDraw, rng: random.Random) -> None:
    """Warm steam curls rising off the fresh loaf, plus airborne flour."""
    for cx, cy in STEAM_ORIGINS:
        _steam_curl(canvas, cx, cy)
    _flour_puff_cloud(canvas)
    _flour_speckle(canvas, rng, 300, 780, 330, 560, 90)


def draw_robot(canvas: ImageDraw.ImageDraw, rng: random.Random) -> None:
    """The robot: head, body, arms lifting the loaf, flour everywhere."""
    bx, hy = 500, 250  # body origin x; head centre
    _draw_head(canvas, bx, hy)
    _draw_body(canvas, bx, 365)
    # Arms reach up and inward to grip the loaf from below.
    _draw_arm(canvas, (bx - 130, 395), (bx - 215, 480), (bx - 165, 545))
    _draw_arm(canvas, (bx + 130, 395), (bx + 215, 480), (bx + 165, 545))
    _lopsided_loaf(canvas)
    _steam_puffs(canvas, rng)
    # Flour dusting on the robot itself: shoulders, head, chest.
    _flour_speckle(canvas, rng, bx - 130, bx + 130, 340, 560, 140)
    _flour_speckle(canvas, rng, bx - 115, bx + 115, 140, 340, 80)


def main() -> None:
    """Render the cartoon in scene order and save entry.png."""
    rng = random.Random(SEED)
    image = Image.new("RGB", CANVAS, PALETTE["wall"])
    canvas = ImageDraw.Draw(image, "RGBA")
    draw_room(canvas)
    draw_props(canvas, rng)
    draw_robot(canvas, rng)
    image.save(OUTPUT, optimize=True)
    print(f"saved {OUTPUT} {image.size}")


if __name__ == "__main__":
    main()
