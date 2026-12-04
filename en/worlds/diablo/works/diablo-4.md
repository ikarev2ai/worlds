# Diablo IV

**World:** [Diablo](../README.md)

**Author:** Blizzard Entertainment

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

Lilith returns to Sanctuary and, through visions, cults and blood, induces people to her project of ending the Eternal Conflict. Tramp, Lorat, Donan, Neirel and their allies investigate her tracks. Inarius seeks to use the conflict to return to heaven. Heroes confront Lilith, and Neurel carries the soul stone with Mephisto, maintaining an uncertain future threat.

## UWI contour

`M[diablo]`; `C(E[lilith])[blood,cults] -> ~H.U + !V`; `E[inarius] <> E[lilith] -> MISMATCH?(E[inarius].U,E[inarius] <> E[lilith]) = TRUE`; `(~E[inarius].U) = UNKNOWN`; `H[wanderer] + H[allies] -> !E[lilith]`; `H[neyrelle] <> M/O[mephisto_stone] -> MAY?(!V)`

## Contribution to the overall stress test

Contrasts two rescue projects from Sanctuary's parents and shows that defeating one carrier preserves the marks and threats of the other.

## Differences from other sources

The card is limited to the main campaign. The events of Vessel of Hatred are not used, so the further outcome of the Mephisto stone is not described.
