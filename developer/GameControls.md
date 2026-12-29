# CHIP-8 Game Controls

Keyboard mappings for the ROMs in `src/chip8emu/roms/`.

## Default Keypad Mapping

`src/chip8emu/keyboard/Chip8KeyPadKeys.py` maps CHIP-8 keys to the standard positional 4×4 COSMAC VIP layout on a QWERTY keyboard (`DEFAULT_KEY_MAP`):

![CHIP-8 Keypad Layout and Modern QWERTY Mapping](../wiki-images/Chip8KeypadLayout.png)

| CHIP-8 Key | QWERTY Key |
| :---: | :---: |
| `1` | `1` |
| `2` | `2` |
| `3` | `3` |
| `C` | `4` |
| `4` | `Q` |
| `5` | `W` |
| `6` | `E` |
| `D` | `R` |
| `7` | `A` |
| `8` | `S` |
| `9` | `D` |
| `E` | `F` |
| `A` | `Z` |
| `0` | `X` |
| `B` | `C` |
| `F` | `V` |

---

## Key Profile Overrides (`chip8emu.ini`)

Set `activeKeyProfile` under `[Emulator]` in `~/.config/chip8emu/chip8emu.ini` to manually activate an additive override section on top of the default QWERTY mapping (unlisted QWERTY keys remain active):

```ini
[Emulator]
cyclesPerTick = 10
activeKeyProfile = Default

[Tank]
UP = 0x8
DOWN = 0x2
LEFT = 0x4
RIGHT = 0x6
SPACE = 0x5

[Missile]
SPACE = 0x8
```

* Supported override key names: `UP`, `DOWN`, `LEFT`, `RIGHT`, `SPACE`.
* Supported `activeKeyProfile` values (defined in `KeyProfile`): `Default`, `Blinky`, `Blitz`, `Brix`, `Invaders`, `Missile`, `Pong`, `Tank`.
* `[Tank]` and `[Missile]` are pre-populated in `chip8emu.ini`; restart `chip8emu` after changing `activeKeyProfile`.

---

## Games

### Missile (`src/chip8emu/roms/Missile`)

* **Goal:** Shoot all 8 moving targets across the top of the screen within 10 shots (max score: `40`, 5 points per hit). The launcher slides back and forth automatically.
* **Controls:**

| Action | CHIP-8 Key | QWERTY Key | `Missile` Profile Override |
| :--- | :---: | :---: | :---: |
| Fire missile | `0x8` | `S` | `Space` |

* **Tip:** Hold the fire key briefly if a quick tap occurs while the game is waiting in its delay-timer loop (`0x0253`–`0x0257`).

### Tank (`src/chip8emu/roms/Tank`)

* **Goal:** Move the tank around the playfield and shoot the target (note that **Up** and **Down** are inverted relative to the keypad grid: `0x8` moves up and `0x2` moves down).
* **Controls:**

| Action | CHIP-8 Key | QWERTY Key | `Tank` Profile Override |
| :--- | :---: | :---: | :---: |
| Move up | `0x8` | `S` | `Up` |
| Move down | `0x2` | `2` | `Down` |
| Move left | `0x4` | `Q` | `Left` |
| Move right | `0x6` | `E` | `Right` |
| Fire | `0x5` | `W` | `Space` |

* **Note:** Verified directly from `src/chip8emu/roms/Tank` (`0x0234`–`0x023a`, `0x0288`–`0x0296`, `0x02c6`–`0x02c8`, and `0x039a`–`0x03a8`).
