# Mortal Kombat II

**World:** [Mortal Kombat (original continuity)](../README.md)

**Author:** Midway Games

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

Shang Zong offers Shao Kahn a new tournament in the Outer World, and an attack on Wu Shi Academy forces Earth's defenders to take on the challenge. Kitana learns about her own origins and the creation of Milina. Liu Kang defeats Shao Kang, but the defeat of the emperor does not eliminate the prepared workaround through Sindel.

## UWI contour

`M[mortal_kombat]`; `C(E[shao_kahn]) + E[shang_tsung] -> M[outworld] <> W/P[earth] + !H/E`; `E[mileena] <> E[kitana] -> MISMATCH?(E[mileena].U,E[mileena] <> E[kitana]) = TRUE`; `(~E[mileena].U) = UNKNOWN`; `TRANSMIT?(E[kitana].U,E[mileena].U) = FALSE`; `H[liu_kang] -> (E[shao_kahn] <> W/P[earth]) = FALSE`; `E[shang_tsung] <> E[quan_chi] -> +E[sindel]`

## Contribution to the overall stress test

Adds Shao Kahn's direct rule, Milina's synthetic origins and the hidden outline of the invasion after a formal defeat.

## Differences from other sources

— none
