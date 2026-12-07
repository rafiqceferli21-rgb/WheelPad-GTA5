# WheelPad for GTA V

Drive GTA V with a **steering wheel and pedals** (Logitech G29 and others), free and without mods.

WheelPad reads your wheel and shows it to Windows as a **virtual Xbox 360 controller**. GTA V supports Xbox controllers natively, so steering, gas and brake are fully analog. No game files are touched.

**[Azərbaycanca aşağıda ↓](#azərbaycanca)**

---

## Features
- Full analog steering, gas and brake
- Works up to **900°** of wheel rotation, with adjustable sensitivity
- Removes GTA's steering dead zone, so the car turns from the very first degree
- Clutch pedal works as the **handbrake** (for drifting)
- Wheel buttons and D-pad mapped to Xbox buttons
- Calibration wizard, so other wheels work too (G920, G923, Thrustmaster, ...)
- Settings apply live while you play
- English and Azerbaijani

## Requirements
- Windows 10 / 11 (64-bit)
- Your wheel's driver (for Logitech: **G HUB**)
- **ViGEmBus** driver: <https://github.com/nefarius/ViGEmBus/releases>. Install it, then restart your PC.

## How to use
1. Download `WheelPad.exe` from **Releases** and put it in its own folder.
2. Plug in your wheel and start `WheelPad.exe`.
3. **First start only:** follow the calibration steps on screen (press each pedal, turn the wheel). It takes about 30 seconds.
4. When you see **RUNNING!**, keep the window open and start GTA V.
5. Close the window when you are done.

> Windows may show "Windows protected your PC" because the exe is not signed. Click **More info → Run anyway**. The full source code is in this repository if you prefer to run it with Python.

## Controls (G29 defaults)
| Wheel | GTA V |
|---|---|
| Steering wheel | Steer |
| Right pedal | Gas |
| Middle pedal | Brake / reverse |
| Left pedal (clutch) | Handbrake |
| Right paddle | Handbrake (RB) |
| Left paddle | LB |
| ✕ / □ / ○ / △ | A / X / B / Y (△ = exit vehicle) |
| D-pad | D-pad (radio, headlights) |
| L3 / L2 | Horn |
| Options / Share | Start / Back |

## Settings
Edit `g29_config.json` (created next to the exe after calibration). Changes apply within one second.

| Setting | What it does |
|---|---|
| `steer_gain` | Steering sensitivity. `1.0` = full lock at 900°, `1.5` ≈ 600°, `2.0` ≈ 450° |
| `steer_anti_deadzone` | Removes GTA's dead zone. Raise (e.g. `0.30`) if the car ignores small turns, lower (`0.20`) if the centre is too twitchy |
| `clutch_as` | Xbox button for the clutch pedal (`"RB"` = handbrake), or `null` |
| `buttons` | Wheel button number → Xbox button. Run `WheelPad.exe --buttons` to see the numbers |
| `lang` | `"en"` or `"az"` |

Command-line options: `--calibrate` (calibrate again), `--buttons` (button test), `--lang en|az`.

## Tips
- Set your wheel's rotation to 900° in G HUB (**Operating Range**).
- There is no force feedback, because an Xbox controller has none. Turn on **Centering Spring** in G HUB so the wheel returns to centre.
- If the game shows keyboard prompts, turn the wheel or press a pedal and it switches to the controller.

## FAQ
**Does it work in GTA Online?** WheelPad does not modify the game; the game only sees a normal Xbox controller. Use it at your own risk, as with any third-party tool.

**My antivirus flags the exe.** Python programs packed with PyInstaller are sometimes falsely flagged. The source is here, so you can check it or run `g29_gta.py` directly with Python.

## Run from source
```
pip install pygame vgamepad
python g29_gta.py
```
Build the exe: `pip install pyinstaller` then
`pyinstaller --onefile --console --name WheelPad --collect-all vgamepad g29_gta.py`

## License
MIT. Not affiliated with Rockstar Games, Take-Two or Logitech.

---

## Azərbaycanca

GTA V-i **sükan və pedallarla** sürün (Logitech G29 və başqaları). Pulsuzdur, mod lazım deyil.

WheelPad sükanınızı oxuyur və Windows-a özünü **virtual Xbox 360 controller** kimi göstərir. GTA V Xbox controller-i tam dəstəkləyir, ona görə sükan, qaz və əyləc yumşaq (analog) işləyir. Oyun fayllarına toxunulmur.

### Nə lazımdır
- Windows 10 / 11 (64-bit)
- Sükanın drayveri (Logitech üçün: **G HUB**)
- **ViGEmBus** drayveri: <https://github.com/nefarius/ViGEmBus/releases>. Quraşdırın və kompüteri yenidən başladın.

### Necə istifadə etmək
1. **Releases** bölməsindən `WheelPad.exe` faylını yükləyin və ayrıca qovluğa qoyun.
2. Sükanı taxın və `WheelPad.exe` faylını açın.
3. **Yalnız ilk dəfə:** ekrandakı kalibrasiya addımlarını edin (pedalları basın, sükanı çevirin). Təxminən 30 saniyə çəkir.
4. **İŞLƏYİR!** yazısı çıxanda pəncərəni bağlamayın və GTA V-i açın.
5. Oyunu bitirəndə pəncərəni bağlayın.

> Windows "Windows protected your PC" yaza bilər, çünki exe imzalanmayıb. **More info → Run anyway** basın.

### İdarəetmə
| Sükan | GTA V |
|---|---|
| Sükan | Sükan |
| Sağ pedal | Qaz |
| Orta pedal | Əyləc / geri |
| Sol pedal (debriyaj) | Əl əyləci |
| Sağ paddle | Əl əyləci |
| △ | Maşından düşmək |
| D-pad | Radio, faralar |
| L3 / L2 | Siqnal |

### Ayarlar
`g29_config.json` faylını dəyişin. Dəyişiklik 1 saniyəyə tətbiq olunur.
- `steer_gain`: sükanın həssaslığı. `1.0` = 900°, `1.5` ≈ 600°, `2.0` ≈ 450°
- `steer_anti_deadzone`: GTA-nın ölü zonasını aradan qaldırır. Kiçik dönüşlər işləmirsə artırın (`0.30`), mərkəz çox həssasdırsa azaldın (`0.20`)
- `lang`: dil, `"az"` və ya `"en"`

### Məsləhətlər
- G HUB-da sükanın **Operating Range** parametrini 900° edin.
- Force feedback yoxdur. Sükanın mərkəzə qayıtması üçün G HUB-da **Centering Spring**-i yandırın.
