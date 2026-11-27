"""Play one Algoritmika balloon round using the visible keyboard highlight."""

import argparse
import ctypes as C
from ctypes import wintypes as W
from dataclasses import dataclass
import sys
import time

import numpy as np
from PIL import ImageGrab


# Physical key positions. Chrome reports these positions regardless of layout.
SCAN_ROWS = (
    (0x29, *range(0x02, 0x0E), 0x0E),
    (0x0F, *range(0x10, 0x1C), 0x2B),
    (0x3A, *range(0x1E, 0x29), 0x1C),
    (0x2A, *range(0x2C, 0x36), 0x36),
)
LABELS = ("Ё1234567890-=←", "⇥ЙЦУКЕНГШЩЗХЪ\\", "⇪ФЫВАПРОЛДЖЭ↵", "⇧ЯЧСМИТЬБЮ.⇧")
KEY_UP = 0x0002
KEY_UNICODE = 0x0004


class KeyboardInput(C.Structure):
    _fields_ = [("virtual_key", W.WORD), ("scan", W.WORD), ("flags", W.DWORD),
                ("time", W.DWORD), ("extra_info", C.c_size_t)]


class MouseInput(C.Structure):
    _fields_ = [("x", W.LONG), ("y", W.LONG), ("data", W.DWORD), ("flags", W.DWORD),
                ("time", W.DWORD), ("extra_info", C.c_size_t)]


class InputData(C.Union):
    # Match the size and alignment of the Windows INPUT union.
    _fields_ = [("keyboard", KeyboardInput), ("mouse", MouseInput)]


class Input(C.Structure):
    _fields_ = [("kind", W.DWORD), ("data", InputData)]


@dataclass(frozen=True)
class Key:
    label: str
    scan: int
    x: int
    top: int
    bottom: int


def runs(mask):
    return np.flatnonzero(np.diff(np.r_[False, mask, False])).reshape(-1, 2)


def find_keyboard(frame):
    height, width = frame.shape[:2]
    left, right = width // 10, width * 9 // 10
    first_y = height * 60 // 100
    bright = frame[first_y:, left:right].max(axis=2) > 145
    edges = []
    for y, row in enumerate(bright, start=first_y):
        spans = [(a + left, b + left) for a, b in runs(row) if b - a >= 18]
        if len(spans) not in (12, 13, 14):
            continue
        if abs((spans[0][0] + spans[-1][1]) / 2 - width / 2) > width * 0.04:
            continue
        if edges and y - edges[-1][0] <= 2:
            continue
        edges.append((y, spans))

    for i in range(len(edges) - 7):
        group = edges[i:i + 8]
        if [len(spans) for _, spans in group] != [14, 14, 14, 14, 13, 13, 12, 12]:
            continue
        keys = []
        for row, (top, spans), (bottom, _) in zip(range(4), group[::2], group[1::2]):
            if not 25 <= bottom - top <= 85:
                break
            keys.extend(Key(label, scan, (a + b) // 2, top, bottom)
                        for label, scan, (a, b) in zip(LABELS[row], SCAN_ROWS[row], spans))
        if len(keys) == 53:
            last_top, last_bottom = group[-2][0], group[-1][0]
            key_height = last_bottom - last_top
            space_edges = []
            for y in range(last_bottom + 3, min(height, last_bottom + 2 * key_height)):
                stripe = frame[y, width * 43 // 100:width * 57 // 100]
                if np.mean(stripe.max(axis=1) > 145) > .98:
                    if not space_edges or y - space_edges[-1] > 2:
                        space_edges.append(y)
            if len(space_edges) == 2 and abs(space_edges[1] - space_edges[0] - key_height) <= 4:
                return [*keys, Key("Space", 0x39, width // 2, *space_edges)]
    raise ValueError("The game's four illuminated keyboard rows were not found.")


def highlighted_key(frame, keys):
    scores = []
    for key in keys:
        strips = frame[[key.top, key.bottom], key.x - 10:key.x + 11].astype(np.int16)
        scores.append(np.count_nonzero((strips.max(2) > 105) & (np.ptp(strips, axis=2) > 55)))
    order = np.argsort(scores)
    best, second = order[-2:][::-1]
    if scores[best] >= 12 and scores[best] - scores[second] >= 7:
        return keys[best]
    return None


def first_balloon(frame, top):
    height, width = frame.shape[:2]
    left = int(width * .34)
    # Sample the flight path above the keyboard. Exclude the hand and the needle.
    region = frame[int(top * .37):int(top * .71), left:]
    color = (region.max(axis=2) > 145) & (np.ptp(region, axis=2) > 78)
    columns = np.count_nonzero(color, axis=0) >= max(8, height // 75)
    for a, b in runs(columns):
        if b - a >= width * .045:
            return int(left + a)
    return None


def round_result(frame, keyboard_top):
    height, width = frame.shape[:2]
    modal = frame[height * 47 // 100:height * 58 // 100, width * 41 // 100:width * 59 // 100]
    if np.mean(modal.min(axis=2) > 232) < .72:
        return None
    separator = frame[int(keyboard_top * .81):keyboard_top, width * 15 // 100:width * 85 // 100]
    r, g, b = separator.astype(np.int16).transpose(2, 0, 1)
    if np.any(np.mean((g > r + 20) & (g > b + 12), axis=1) > .85):
        return "passed"
    return "failed"


class WindowsGame:
    def __init__(self):
        self.user32 = C.windll.user32
        self.user32.SetProcessDpiAwarenessContext(C.c_void_p(-4))
        self.user32.GetForegroundWindow.restype = W.HWND
        self.handle = self.user32.GetForegroundWindow()
        self.title = self.window_title()
        if not self.title.endswith(" - Google Chrome"):
            raise ValueError("Bring the Chrome game tab to the foreground.")
        self.box = self.bounds()

    def window_title(self):
        title = C.create_unicode_buffer(512)
        self.user32.GetWindowTextW(self.handle, title, len(title))
        return title.value

    def bounds(self):
        rect, origin = W.RECT(), W.POINT()
        if not (self.user32.GetClientRect(self.handle, C.byref(rect))
                and self.user32.ClientToScreen(self.handle, C.byref(origin))):
            raise ValueError("Chrome's client area is unavailable.")
        return (origin.x, origin.y, origin.x + rect.right, origin.y + rect.bottom)

    def check_target(self):
        if self.user32.GetAsyncKeyState(0x1B) & 0x8000:
            raise ValueError("Escape pressed. Stopped sending keys.")
        if (self.user32.GetForegroundWindow() != self.handle
                or self.window_title() != self.title or self.bounds() != self.box):
            raise ValueError("Chrome lost focus or the game window moved. Stopped sending keys.")

    def frame(self):
        self.check_target()
        return np.asarray(ImageGrab.grab(bbox=self.box, all_screens=True))

    def press(self, key, literal=False):
        self.check_target()
        if literal:
            char = " " if key.label == "Space" else key.label.lower()
            events = (Input * 2)(*(
                Input(1, InputData(keyboard=KeyboardInput(0, ord(char), flags, 0, 0)))
                for flags in (KEY_UNICODE, KEY_UNICODE | KEY_UP)
            ))
            if self.user32.SendInput(2, events, C.sizeof(Input)) != 2:
                raise ValueError(f"Windows rejected {key.label} input.")
            return
        virtual_key = self.user32.MapVirtualKeyW(key.scan, 1)
        self.user32.keybd_event(virtual_key, key.scan, 0, 0)
        self.user32.keybd_event(virtual_key, key.scan, KEY_UP, 0)


def play(game, observe_only, time_limit):
    initial = game.frame()
    keys = find_keyboard(initial)
    start_key = highlighted_key(initial, keys)
    if start_key is None or first_balloon(initial, keys[0].top) is None:
        raise ValueError("Open the balloon game's start screen before running the solver.")
    print(f"Keyboard found. Start key: {start_key.label}.", flush=True)
    if observe_only:
        return 0

    # The Ё-start variant ignored US Backquote. It also ignored physical Latin keys after
    # a literal start, so keep sending Cyrillic text for that round.
    literal = start_key.label == "Ё"
    game.press(start_key, literal)
    start = last_progress = time.perf_counter()
    last_press = 0.0
    last_key = None
    count = 0
    while time.perf_counter() - start < time_limit:
        frame = game.frame()
        now = time.perf_counter()
        result = round_result(frame, keys[0].top)
        if result:
            print(f"Round {result}. Sent {count} gameplay keys in {now - start:.2f}s.", flush=True)
            return 0 if result == "passed" else 1
        if now - last_progress > 8:
            break
        if now - start < 3 or now - last_press < .09:
            continue
        key = highlighted_key(frame, keys)
        balloon = first_balloon(frame, keys[0].top)
        if key is None or balloon is None or balloon > frame.shape[1] * .79:
            continue
        if key == last_key and now - last_press < .22:
            # Consecutive balloons can use the same key. Give the highlight time to update.
            continue
        game.press(key, literal)
        last_key = key
        last_press = last_progress = now
        count += 1
        print(f"{now - start:6.2f}s  {key.label}  x={balloon}", flush=True)
    print(f"No result detected after {count} gameplay keys. Check Chrome.", flush=True)
    return 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--observe", action="store_true", help="Verify detection without sending keys.")
    parser.add_argument("--seconds", type=int, default=110, help="Maximum seconds for one round.")
    parser.add_argument("--arm-delay", type=float, default=0, help="Seconds to switch to Chrome before capture.")
    args = parser.parse_args()
    if sys.platform != "win32":
        parser.exit(2, "The live runner requires Windows.\n")
    try:
        time.sleep(max(0.0, args.arm_delay))
        return play(WindowsGame(), args.observe, args.seconds)
    except (ValueError, KeyboardInterrupt) as error:
        parser.exit(2, f"{error or 'Stopped.'}\n")


if __name__ == "__main__":
    sys.exit(main())
