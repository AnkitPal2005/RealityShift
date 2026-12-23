# 23 Dec 2026 voices -> Shorts

Copy each file to `<project>/output/work/<short>/files/narrator.mp3`, then run
`python make.py <short> --kiki-split --check-voice` and `python make.py <short> --engine files`
from the project folder (RS = `RealityShift/`, DR = `SanatanKatha/`).

| File ends with | Short | Project |
|---|---|---|
| 2063 | pralay_missile | RS |
| 7571 | s400_sudarshan | RS |
| 3287 | rudra_helicopter | RS |
| 2026 | ins_nilgiri_p17a | RS |
| 8937 | pinaka_er_rocket | RS |
| 9140 | astra_mk2_missile | RS |
| 6548 | walong_1962 | RS |
| 7454 | rezang_la_1962 | RS |
| 1630 | kumbhakarna_neend | DR |
| 8423 | eklavya_drona | DR |
| 2171 | geeta_niyam_26_karm | DR |
| 6674 | geeta_niyam_25_waqt | DR |
| 8755 | geeta_niyam_24_himmat | DR |
| 4797 | geeta_niyam_23_akelapan | DR |
| 6560 | bhishma_vs_parashuram | DR (already rendered) |
| 5837 | parashuram_ram | DR (already rendered) |

Known split problems (voice runs lines together). For these 4, after `--kiki-split`, run from the repo root:
`python fixcut.py RealityShift <short>` - it reads the correct cuts below and rewrites the clips. Then render.
- rudra_helicopter: lines 5-7 land in one clip. Correct cuts (s): 7.0 15.55 24.63 34.72 45.52 54.69
- pralay_missile: line 6 ends too early. Correct cuts (s): 7.55 16.07 24.49 32.35 41.43 49.96 58.0
- s400_sudarshan: lines 7/8 shifted. Correct cuts (s): 6.33 13.54 21.9 28.79 34.61 38.93 50.0 58.70
- pinaka_er_rocket: line 4 runs into scene 5. Correct cuts (s): 5.95 15.16 25.52 35.26 46.44 57.87
