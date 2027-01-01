# Zelda: Majora's Mask 3D Recompiled for PS5

An unofficial PS5 port of Majora's Mask 3D, based on [TriAevum](https://github.com/coccofresco/TriAevum) by coccofresco (its PC version of this game is called Moonfall Curse).

**No game files are included.** You need your own European copy of the game (CTR-P-AJRP), dumped and decrypted by you.

> Version 0.9.0. It has been played on one PS5 through the first days of the game, not to the end. Keep a copy of your saves.

## What it does
- The recompiled game runs natively on the PS5, in 1080p, on one screen.
- DualSense controls, with matching button pictures in the menus.
- D-pad right takes the ocarina out and puts it away.
- Fixes made for this port: the crash at the change of day, dialogs that closed by themselves, and bright edges during area changes.
- "Return to title screen" and optional cheats in the R3 menu. Cheats are off unless you turn them on.

## What you need
- A PS5 that can run homebrew, with an FTP server.
- A Windows PC.
- Your own decrypted European Majora's Mask 3D dump (CTR-P-AJRP).
- About 1.5 GB free on the PS5 for the game files, plus about 350 MB for the app.

## Install
1. Download `Majoras-Mask-3D-Recompiled-PS5-v0.9.0.zip`, extract it and copy the `PPSA99471` folder to `/data/homebrew` on the PS5.
2. On your PC, run `Majoras-Mask-3D-Recompiled-PS5-Setup-v0.9.0.exe`. Windows may say the publisher is unknown, because the program is not signed. Compare its SHA-256 with `SHA256SUMS.txt`.
3. In the Setup window, download the official TriAevum package, extract it and run TriAevumForge. Choose your dump and wait until it says the game is ready.
4. Back in Setup, choose that folder, enter your PS5's address and press **Send to the PS5**. Keep the game closed meanwhile.
5. Start the game.

Setup only reads your TriAevum folder. It never replaces saves or settings that are already on the PS5. If it is interrupted, run it again: finished files are kept.

## Controls
| Button | Action |
|---|---|
| R3 | Menu (settings, cheats, return to title) |
| L3 + R3 | Graphics settings |
| D-pad right, or R2 + Cross | Ocarina |
| Options | Items; on the ocarina screen, the song list |
| R2 + Square / R2 + Triangle | Items I and II |
| R2 + Options | Bombers' Notebook, once you own it |
| Right stick | Camera |

## Known limits
- Only the European version works.
- iMMERSE MXAO, an effect in TriAevum's PC version, is not included: its author's permission covers TriAevum only.
- Setup prepares the files on Windows only.

## Credits
**Based on TriAevum (Moonfall Curse) by coccofresco**: https://github.com/coccofresco/TriAevum
With contributions to TriAevum by 999sian, Pablo Souza, OTPR26 (Ocarina ReTuned) and WINDROID-EMU.
**PS5 port:** Aykoth, with AI-assisted development (Claude).
**Original game:** Nintendo and Grezzo.

Interface and game improvements:
- mm3d-dekui (single-screen interface): tgacquin and contributors
- Project Restoration (gameplay fixes and HD HUD): leoetlino and contributors
- SingleScreen / TopScreen: M-1 (rlgcarrot), with free-camera work by RobertoNessy and HD textures by HenrikoMagnifico. The SingleScreen HD font is not in our files; it comes with TriAevum's official package.

Technology:
- Azahar and Citra contributors; nihstro
- Ship of Harkinian (HarbourMasters) and libultraship (kenix3)
- NVIDIA NRI; AMD FidelityFX; Intel XeGTAO; Godot Engine contact shadows; SMAA (Jorge Jimenez, Jose I. Echevarria and co-authors)
- Dusklight (TwilitRealm) and Aurora (Luke Street): controller design
- SDL and SDL_GameControllerDB; Zstandard (Meta); shaderc (Google); nlohmann/json (Niels Lohmann); Dear ImGui (Omar Cornut); Fira Sans (Mozilla, Telefonica)
- Documentation that guided TriAevum: 2Ship2Harkinian, zeldaret/mm and the MM3D decompilation

PS5 tools:
- ps5-payload-sdk: John Törnblom and contributors
- PS5 kit: Cloudiny, built from PS5_Longshot, PS5_Vulkan and PS5_Mesa
- Mesa RADV: the Mesa contributors
- SDL for PS5: the ps5-payload-dev contributors


## Source and licence
GPL-3.0-or-later for the port; every component keeps its own licence (`LICENSES` and `THIRD_PARTY_NOTICES.md`). The source here leaves out the parts this project may not pass on: the iMMERSE module and the SingleScreen files. Build steps are in `scripts/build-release-mm3d.sh`; some code is generated from your own dump while building and is not published.

This is a free fan project, not affiliated with or endorsed by Nintendo, Grezzo, Sony or TriAevum. Made with AI assistance.
