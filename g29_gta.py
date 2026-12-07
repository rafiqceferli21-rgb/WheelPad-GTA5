"""
WheelPad for GTA V
Turns a steering wheel (Logitech G29 and others) into a virtual Xbox 360
controller, so GTA V can be driven with a wheel and pedals. No game mods:
the game only sees an Xbox controller.

  WheelPad.exe               run (calibrates the first time)
  WheelPad.exe --calibrate   calibrate again
  WheelPad.exe --buttons     show the number of each wheel button
  WheelPad.exe --lang en|az  force the language

License: MIT
"""
import json
import os
import sys
import time
import warnings

# The slim exe leaves out pygame's image/font/sound parts, which we do not use.
warnings.filterwarnings("ignore", message=r"import \w+:", category=RuntimeWarning)

# Keep reading the wheel while the game window has focus.
os.environ["SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS"] = "1"
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame  # noqa: E402

VERSION = "1.0.0"

# Next to WheelPad.exe when frozen, next to this script otherwise.
if getattr(sys, "frozen", False):
    HERE = os.path.dirname(os.path.abspath(sys.executable))
else:
    HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(HERE, "g29_config.json")

VIGEM_URL = "https://github.com/nefarius/ViGEmBus/releases"

# --------------------------------------------------------------------------- text

TEXT = {
    "en": {
        "title": "WheelPad for GTA V",
        "waiting": "No wheel found. Plug in your wheel... (Ctrl+C to quit)",
        "found": "Found: {}",
        "no_vigem": ("Could not create the virtual Xbox controller.\n"
                     "Install the ViGEmBus driver, then restart your PC:\n  {}"),
        "cal_title": "=== CALIBRATION ===",
        "cal_wheel": "Wheel: {}  (axes: {})",
        "cal_rest": "\n1) Press each pedal all the way once and RELEASE it, centre the wheel, then press Enter...",
        "cal_press": "\n2) Press the {} pedal ALL THE WAY, hold it and press Enter...",
        "cal_skip": "   {} not detected, skipping.",
        "cal_ok": "   OK: axis {}  ({:+.2f} -> {:+.2f})",
        "cal_release": "   Now release the pedal, press Enter...",
        "cal_steer": "\n3) Turn the wheel about 90 degrees to the RIGHT, hold it, press Enter...",
        "cal_steer_ok": "   OK: steering axis {}",
        "cal_saved": "\nSaved: {}\n",
        "gas": "GAS", "brake": "BRAKE", "clutch": "CLUTCH",
        "btn_test": "Press the wheel's buttons to see their numbers. Ctrl+C to quit.",
        "btn": "  button {}", "dpad": "  D-pad {}",
        "running": "RUNNING! Start GTA V and drive. Keep this window open.",
        "quit": "Press Ctrl+C or close this window to stop.\n",
        "status": "\r  steer {:+.2f}   gas {:4.0%}   brake {:4.0%}   clutch {:4.0%}   ",
        "reloaded": "\n  [settings reloaded]",
        "lost": "\n  Wheel disconnected. Waiting for it...",
        "closed": "\nStopped.",
        "press_enter": "Press Enter to close...",
    },
    "az": {
        "title": "WheelPad — GTA V üçün",
        "waiting": "Sükan tapılmadı. Sükanı USB-yə taxın... (çıxmaq: Ctrl+C)",
        "found": "Tapıldı: {}",
        "no_vigem": ("Virtual Xbox controller yaradıla bilmədi.\n"
                     "ViGEmBus drayverini quraşdırın və kompüteri yenidən başladın:\n  {}"),
        "cal_title": "=== KALİBRASİYA ===",
        "cal_wheel": "Sükan: {}  (oxlar: {})",
        "cal_rest": "\n1) Hər pedalı bir dəfə sonadək basıb BURAXIN, sükanı ortaya qoyun, sonra Enter...",
        "cal_press": "\n2) {} pedalını SONADƏK basıb saxlayın və Enter basın...",
        "cal_skip": "   {} tapılmadı, keçirəm.",
        "cal_ok": "   OK: ox {}  ({:+.2f} -> {:+.2f})",
        "cal_release": "   İndi pedalı buraxın, Enter...",
        "cal_steer": "\n3) Sükanı SAĞA təxminən 90° çevirib saxlayın, Enter...",
        "cal_steer_ok": "   OK: sükan oxu {}",
        "cal_saved": "\nYadda saxlandı: {}\n",
        "gas": "QAZ", "brake": "ƏYLƏC", "clutch": "DEBRİYAJ",
        "btn_test": "Sükanın düymələrini basın, nömrəsi görünəcək. Çıxmaq: Ctrl+C.",
        "btn": "  düymə {}", "dpad": "  D-pad {}",
        "running": "İŞLƏYİR! GTA 5-i açın və sürün. Bu pəncərəni bağlamayın.",
        "quit": "Dayandırmaq üçün Ctrl+C basın və ya pəncərəni bağlayın.\n",
        "status": "\r  sükan {:+.2f}   qaz {:4.0%}   əyləc {:4.0%}   debriyaj {:4.0%}   ",
        "reloaded": "\n  [ayarlar yeniləndi]",
        "lost": "\n  Sükan ayrıldı. Gözləyirəm...",
        "closed": "\nBağlandı.",
        "press_enter": "Bağlamaq üçün Enter basın...",
    },
}


def detect_lang():
    if "--lang" in sys.argv:
        i = sys.argv.index("--lang")
        if i + 1 < len(sys.argv) and sys.argv[i + 1] in TEXT:
            return sys.argv[i + 1]
    try:
        with open(CONFIG_PATH, encoding="utf-8") as f:
            lang = json.load(f).get("lang")
            if lang in TEXT:
                return lang
    except (OSError, ValueError):
        pass
    if sys.platform == "win32":
        import ctypes
        # 0x2C = Azerbaijani primary language id
        if ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF == 0x2C:
            return "az"
    return "en"


LANG = detect_lang()


def t(key, *args):
    s = TEXT[LANG][key]
    return s.format(*args) if args else s


def setup_console():
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.kernel32.SetConsoleOutputCP(65001)
        ctypes.windll.kernel32.SetConsoleCP(65001)
        try:
            ctypes.windll.kernel32.SetConsoleTitleW(f"{t('title')} {VERSION}")
        except Exception:
            pass
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass

# ------------------------------------------------------------------------ config


DEFAULT_CONFIG = {
    # filled in by calibration
    "steer_axis": 0, "steer_center": 0.0, "steer_invert": False,
    "gas_axis": 1, "gas_rest": 1.0, "gas_full": -1.0,
    "brake_axis": 2, "brake_rest": 1.0, "brake_full": -1.0,
    "clutch_axis": 3, "clutch_rest": 1.0, "clutch_full": -1.0,
    # 1.0 = full lock at the end of the wheel's range (900° on a G29).
    # Bigger = more sensitive (1.5 ≈ 600°, 2.0 ≈ 450°).
    "steer_gain": 1.0,
    # GTA ignores small stick moves; this pushes past that dead zone.
    "steer_anti_deadzone": 0.25,
    # clutch pedal acts as handbrake (RB) when pressed past this; null to disable
    "clutch_as": "RB", "clutch_threshold": 0.5,
    # wheel button number -> Xbox button (see --buttons). Defaults are for a G29.
    "buttons": {
        "0": "A", "1": "X", "2": "B", "3": "Y",
        "4": "RB", "5": "LB",
        "6": "R3", "7": "L3",
        "8": "BACK", "9": "START",
        "10": "R3", "11": "L3",
    },
}


def load_config():
    cfg = dict(DEFAULT_CONFIG)
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg.update(json.load(f))
    return cfg


def save_config(cfg):
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2, ensure_ascii=False)

# ------------------------------------------------------------------------- wheel


def find_wheel():
    """Wait until a wheel is connected and return it."""
    pygame.init()
    shown = False
    while True:
        pygame.joystick.quit()
        pygame.joystick.init()
        sticks = []
        for i in range(pygame.joystick.get_count()):
            js = pygame.joystick.Joystick(i)
            js.init()
            name = js.get_name().lower()
            # never pick our own virtual Xbox pad
            if "xbox" in name or "x-box" in name or "xinput" in name:
                continue
            sticks.append(js)
        for js in sticks:
            if any(w in js.get_name().lower() for w in ("wheel", "g29", "g920", "g923", "logitech", "thrustmaster", "fanatec")):
                return js
        if sticks:
            return sticks[0]
        if not shown:
            print(t("waiting"))
            shown = True
        time.sleep(2)


def read_axes(js, samples=20):
    vals = [0.0] * js.get_numaxes()
    for _ in range(samples):
        pygame.event.pump()
        for i in range(js.get_numaxes()):
            vals[i] += js.get_axis(i) / samples
        time.sleep(0.01)
    return vals


def calibrate(js):
    cfg = dict(DEFAULT_CONFIG)
    if os.path.exists(CONFIG_PATH):
        cfg.update(load_config())
    print("\n" + t("cal_title"))
    print(t("cal_wheel", js.get_name(), js.get_numaxes()))
    input(t("cal_rest"))
    rest = read_axes(js)

    used = set()
    for key in ("gas", "brake", "clutch"):
        input(t("cal_press", t(key)))
        now = read_axes(js)
        diffs = [(abs(now[i] - rest[i]), i) for i in range(len(now)) if i not in used]
        best, axis = max(diffs) if diffs else (0, None)
        if best < 0.3:
            print(t("cal_skip", t(key)))
            cfg[f"{key}_axis"] = None
            continue
        used.add(axis)
        cfg[f"{key}_axis"], cfg[f"{key}_rest"], cfg[f"{key}_full"] = axis, rest[axis], now[axis]
        print(t("cal_ok", axis, rest[axis], now[axis]))
        input(t("cal_release"))

    input(t("cal_steer"))
    now = read_axes(js)
    diffs = [(abs(now[i] - rest[i]), i) for i in range(len(now)) if i not in used]
    _, axis = max(diffs)
    cfg["steer_axis"], cfg["steer_center"] = axis, rest[axis]
    cfg["steer_invert"] = now[axis] < rest[axis]
    print(t("cal_steer_ok", axis))

    save_config(cfg)
    print(t("cal_saved", CONFIG_PATH))
    return cfg


def button_test(js):
    print(t("btn_test"))
    while True:
        for e in pygame.event.get():
            if e.type == pygame.JOYBUTTONDOWN:
                print(t("btn", e.button))
            elif e.type == pygame.JOYHATMOTION and e.value != (0, 0):
                print(t("dpad", e.value))
        time.sleep(0.01)

# --------------------------------------------------------------------------- run


def pedal(value, rest, full):
    span = full - rest
    if abs(span) < 1e-3:
        return 0.0
    return min(1.0, max(0.0, (value - rest) / span))


def make_pad():
    try:
        import vgamepad as vg
        return vg, vg.VX360Gamepad()
    except Exception:
        print(t("no_vigem", VIGEM_URL))
        input(t("press_enter"))
        sys.exit(1)


def run(js, cfg):
    pygame.event.set_blocked(pygame.JOYDEVICEADDED)
    vg, pad = make_pad()
    B = vg.XUSB_BUTTON
    xbox = {
        "A": B.XUSB_GAMEPAD_A, "B": B.XUSB_GAMEPAD_B,
        "X": B.XUSB_GAMEPAD_X, "Y": B.XUSB_GAMEPAD_Y,
        "LB": B.XUSB_GAMEPAD_LEFT_SHOULDER, "RB": B.XUSB_GAMEPAD_RIGHT_SHOULDER,
        "BACK": B.XUSB_GAMEPAD_BACK, "START": B.XUSB_GAMEPAD_START,
        "L3": B.XUSB_GAMEPAD_LEFT_THUMB, "R3": B.XUSB_GAMEPAD_RIGHT_THUMB,
        "UP": B.XUSB_GAMEPAD_DPAD_UP, "DOWN": B.XUSB_GAMEPAD_DPAD_DOWN,
        "LEFT": B.XUSB_GAMEPAD_DPAD_LEFT, "RIGHT": B.XUSB_GAMEPAD_DPAD_RIGHT,
    }

    def apply(cfg):
        return (
            {int(k): xbox[v] for k, v in cfg["buttons"].items() if v in xbox},
            xbox.get(cfg.get("clutch_as") or ""),
            float(cfg["steer_gain"]), float(cfg["steer_anti_deadzone"]),
            -1.0 if cfg.get("steer_invert") else 1.0,
        )

    buttons, clutch_btn, gain, adz, sign = apply(cfg)
    n_axes = js.get_numaxes()
    pygame.event.pump()
    # Some drivers report 0 for a pedal until it is first moved; ignore it until touched.
    start = [js.get_axis(i) for i in range(n_axes)]
    touched = [False] * n_axes

    print(t("running"))
    print(t("quit"))
    last_print = last_check = 0.0
    cfg_mtime = os.path.getmtime(CONFIG_PATH) if os.path.exists(CONFIG_PATH) else 0
    while True:
        try:
            # pygame can fail to convert device events for devices it has not opened
            # (such as our own virtual pad), so only ask for removals.
            events = pygame.event.get(pygame.JOYDEVICEREMOVED)
            pygame.event.pump()
        except (SystemError, KeyError):
            events = []
            pygame.event.clear()
        for e in events:
            if e.instance_id == js.get_instance_id():
                pad.reset()
                pad.update()
                print(t("lost"))
                return  # main() waits for the wheel again

        for i in range(n_axes):
            if not touched[i] and abs(js.get_axis(i) - start[i]) > 0.02:
                touched[i] = True

        def ped(key):
            ax = cfg.get(f"{key}_axis")
            if ax is None or ax >= n_axes or not touched[ax]:
                return 0.0
            return pedal(js.get_axis(ax), cfg[f"{key}_rest"], cfg[f"{key}_full"])

        gas, brake, clutch = ped("gas"), ped("brake"), ped("clutch")

        s = (js.get_axis(cfg["steer_axis"]) - cfg["steer_center"]) * gain * sign
        s = max(-1.0, min(1.0, s))
        if abs(s) > 0.005:
            s = (adz + (1 - adz) * abs(s)) * (1 if s > 0 else -1)
        else:
            s = 0.0

        pad.left_joystick_float(x_value_float=s, y_value_float=0.0)
        pad.right_trigger_float(value_float=gas)
        pad.left_trigger_float(value_float=brake)

        pressed = set()
        for idx, xb in buttons.items():
            if idx < js.get_numbuttons() and js.get_button(idx):
                pressed.add(xb)
        if clutch_btn and clutch > cfg["clutch_threshold"]:
            pressed.add(clutch_btn)
        if js.get_numhats():
            hx, hy = js.get_hat(0)
            if hx < 0: pressed.add(xbox["LEFT"])
            if hx > 0: pressed.add(xbox["RIGHT"])
            if hy > 0: pressed.add(xbox["UP"])
            if hy < 0: pressed.add(xbox["DOWN"])
        for xb in xbox.values():
            (pad.press_button if xb in pressed else pad.release_button)(button=xb)
        pad.update()

        now = time.time()
        # Pick up edits to g29_config.json without restarting.
        if now - last_check > 1.0:
            last_check = now
            try:
                mtime = os.path.getmtime(CONFIG_PATH)
                if mtime != cfg_mtime:
                    cfg_mtime = mtime
                    cfg = load_config()
                    buttons, clutch_btn, gain, adz, sign = apply(cfg)
                    print(t("reloaded"))
            except (OSError, ValueError):
                pass
        if now - last_print > 0.2:
            print(t("status", s, gas, brake, clutch), end="", flush=True)
            last_print = now
        time.sleep(0.004)


def main():
    setup_console()
    print(f"{t('title')} {VERSION}")
    while True:
        js = find_wheel()
        print(t("found", js.get_name()))
        if "--buttons" in sys.argv:
            button_test(js)
        if "--calibrate" in sys.argv or not os.path.exists(CONFIG_PATH):
            cfg = calibrate(js)
            if "--calibrate" in sys.argv:
                sys.argv.remove("--calibrate")
        else:
            cfg = load_config()
        run(js, cfg)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(t("closed"))
