# CHIP-8 Game Controls

Keyboard mappings for the ROMs in `src/chip8emu/roms/`.

## Current Keypad Mapping

`src/chip8emu/keyboard/Chip8KeyPadKeys.py` currently maps CHIP-8 keys **literally** to `0`–`9` and `a`–`f`.

The planned modern positional mapping (standard 4×4 COSMAC VIP layout on QWERTY) is shown alongside for reference:

![CHIP-8 Keypad Layout and Modern QWERTY Mapping](../wiki-images/Chip8KeypadLayout.png)

| CHIP-8 Key | Current Key | Planned Modern Key |
| :---: | :---: | :---: |
| `1` | `1` | `1` |
| `2` | `2` | `2` |
| `3` | `3` | `3` |
| `C` | `c` | `4` |
| `4` | `4` | `Q` |
| `5` | `5` | `W` |
| `6` | `6` | `E` |
| `D` | `d` | `R` |
| `7` | `7` | `A` |
| `8` | `8` | `S` |
| `9` | `9` | `D` |
| `E` | `e` | `F` |
| `A` | `a` | `Z` |
| `0` | `0` | `X` |
| `B` | `b` | `C` |
| `F` | `f` | `V` |

---

## Games

### Missile (`src/chip8emu/roms/Missile`)

* **Goal:** Shoot all 8 moving targets across the top of the screen within 10 shots (max score: `40`, 5 points per hit). The launcher slides back and forth automatically.
* **Controls:**

| Action | CHIP-8 Key | Current Key | Planned Modern Key |
| :--- | :---: | :---: | :---: |
| Fire missile | `0x8` | `8` | `S` |

* **Tip:** Hold the fire key briefly if a quick tap occurs while the game is waiting in its delay-timer loop (`0x0253`–`0x0257`).

### Tank (`src/chip8emu/roms/Tank`)

* **Goal:** Move the tank around the playfield and shoot the target (note that **Up** and **Down** are inverted relative to the keypad grid: `0x8` moves up and `0x2` moves down).
* **Controls:**

| Action | CHIP-8 Key | Current Key | Planned Modern Key |
| :--- | :---: | :---: | :---: |
| Move up | `0x8` | `8` | `S` |
| Move down | `0x2` | `2` | `2` |
| Move left | `0x4` | `4` | `Q` |
| Move right | `0x6` | `6` | `E` |
| Fire | `0x5` | `5` | `W` |

* **Note:** Verified directly from `src/chip8emu/roms/Tank` (`0x0234`–`0x023a`, `0x0288`–`0x0296`, `0x02c6`–`0x02c8`, and `0x039a`–`0x03a8`).e
