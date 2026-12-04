# Mortal Kombat

**World:** [Mortal Kombat (original continuity)](../README.md)

**Author:** Midway Games

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

After nine Goro victories, the Outer World is close to gaining the right to invade Earth. Raiden gathers defenders including Liu Kang, Sonia Blade, Johnny Cage and other fighters. Liu Kang defeats Goro and Shang Tsung, preventing capture. Scorpio and Sub-Zero simultaneously develop a conflict of revenge and hidden manipulation, not reducible to the goal of the tournament.

## UWI contour

`M[mortal_kombat]`; `E[shang_tsung] + E[goro] -> @t[1]..@t[9] -> MAY?(W/P[earth] <> M[outworld])`; `E[raiden] + H[liu_kang] <> E[shang_tsung] -> (!W/P[earth]) = FALSE`; `E[scorpion] <> H[sub_zero] -> MISMATCH?(E[scorpion].U,E[scorpion] <> H[sub_zero]) = TRUE + !H`; `(~E[scorpion].U) = UNKNOWN`

## Contribution to the overall stress test

Introduces the tournament rule as a limitation of inter-world invasion and shows its dependence on individual carriers.

## Differences from other sources

— none
