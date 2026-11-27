import time
import board
import digitalio
from adafruit_rgb_display import st7789

# ───────── 버튼 대응표 (pin_test 결과에 맞춰 수정) ─────────
PIN_MAP = {
    "up": board.D17,
    "down": board.D22,
    "left": board.D27,
    "right": board.D23,
    "start": board.D4,        # 조이스틱 가운데
    "A": board.D6,
    "B": board.D5,
}

pressed = set()
just_pressed = set()

_buttons = {}
for _name, _pin in PIN_MAP.items():
    _b = digitalio.DigitalInOut(_pin)
    _b.switch_to_input(pull=digitalio.Pull.UP)
    _buttons[_name] = _b

# ───────── 디스플레이 ─────────
_cs = digitalio.DigitalInOut(board.CE0)
_dc = digitalio.DigitalInOut(board.D25)
_rst = digitalio.DigitalInOut(board.D24)

_disp = st7789.ST7789(
    board.SPI(), height=240, y_offset=80, rotation=180,
    cs=_cs, dc=_dc, rst=_rst, baudrate=24000000,
)

_backlight = digitalio.DigitalInOut(board.D26)
_backlight.switch_to_output(value=True)           # HIGH = 켜짐

# ───────── 프레임 루프 ─────────
_next = None
_delay = 0.016
_running = True


def _poll():
    now = {name for name, b in _buttons.items() if not b.value}   # 눌림 = LOW
    just_pressed.update(now - pressed)             # 이전엔 없고 지금 있음
    pressed.clear()
    pressed.update(now)


def show(img):
    _disp.image(img.convert("RGB"))               # 확대 없이 240x240 그대로


def after(ms, func):
    global _next, _delay
    _next = func
    _delay = ms / 1000


def run():
    global _next
    while _running and _next is not None:
        start = time.perf_counter()
        _poll()
        func, _next = _next, None
        func()
        left = _delay - (time.perf_counter() - start)
        if left > 0:
            time.sleep(left)
    _backlight.value = False


def close():
    global _running
    _running = False