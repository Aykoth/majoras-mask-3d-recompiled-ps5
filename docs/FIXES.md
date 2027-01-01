# What was fixed or added in this port

"In TriAevum too" means the fault is in the shared code, not only on the PS5. "Confirmed" means seen working on a PS5.

| What players saw | Cause | Fix | State |
|---|---|---|---|
| The game closed at sunrise of the second day | A texture border mode without a stored colour stopped the program. In TriAevum too (their PR #168) | The border colour is passed on to the texture sampler | Confirmed |
| Some dialogs closed by themselves | Prepared texts sat on addresses the game's own text reader cannot use. In TriAevum too (their PR #200) | Texts are realigned when the game loads them (`triaevum_message_archive.h`) | Confirmed |
| Bright edges left and right during area changes | The fade did not cover the widened picture. In TriAevum too (their PR #202) | Full-screen fades now cover everything | Confirmed |
| D-pad right did not take out the ocarina, and its picture was missing | A wrong value for "Tatl is hidden". In TriAevum too ([issue #215](https://github.com/coccofresco/TriAevum/issues/215)) | Value corrected | Confirmed |
| The ocarina could not be put away with the same button | By design | D-pad right now does both (`triaevum_ocarina_toggle.h`) | Confirmed |
| Options did nothing; the items menu was unreachable | The PS5 keeps the Create button for itself | Options opens the items, R2 + Options the Bombers' Notebook | Items confirmed; the notebook has not been confirmed |
| Gear, Masks and Items filled only part of the screen | The original layout of the single-screen interface | Full-screen pages without distortion, even item slots | Confirmed |
| Very long wait at the start of a later session (seen in Ocarina) | Grass files were read one byte at a time | Read in large blocks. The grass itself was removed later | Confirmed |
| Quit left the app hanging | The PS5 refuses a normal process exit | The system closes the app | Confirmed |
| A flash when diving, and streaks when the camera crosses the water | In-between pictures could mix two different effects (suspected). TriAevum's water layer was drawn right at the camera | Only matching objects are blended; the layer fades near the surface | Confirmed in the Ocarina version; not yet reported on here |
| Short pauses when menu text or new textures appear | Uploads waited for the graphics chip | They no longer wait | In 0.9.2 |

**Added:** return to the title screen, six optional cheats (rupees, hearts, magic, items, moon jump, speed), controller navigation in the graphics window, and problem reports.

## Still open
- Short pauses the first time some effects appear, and when a new area loads
- The game has not been played to the end
