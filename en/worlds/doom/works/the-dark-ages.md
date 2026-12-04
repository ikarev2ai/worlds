# DOOM: The Dark Ages

**World:** [DOOM (modern trilogy)](../README.md)

**Author:** id Software

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

Long before the Martian invasion, the Maikra used the Executioner in Argent D'Noor's war with Prince Azraq's armies. Tether limits the independence of the carrier. The conflict around the Heart of Argent, Tyra and Creed Maikr leads to the death of the Executioner's body, his return through the ritual of Commander Valen, and his release from control. The executioner defeats Azraq, but the war of the worlds continues.

## UWI contour

`M[doom]`; `E[maykr] <> H[slayer][tether] -> ~H[slayer]`; `ACCESS?(E[maykr],H[slayer].U) = FALSE`; `C(E[ahzrak]) -> M[argent_dnur] <> W + !V`; `H[slayer] -> !V[slayer_form] -> H[slayer]@M[hell]`; `E[valen] -> H[slayer]@M[hell] -> H[slayer]@W`; `H[slayer] -> !E[kreed] + !E[ahzrak]`; `(!E[thira]) = FALSE`

## Contribution to the overall stress test

Adds the forced use of the carrier as a weapon, the change of form after death and the absence of external evidence of the identity of the returned `U`.

## Differences from other sources

Events precede DOOM (2016), although the game was released later. General analysis uses the chronology of history and does not include subsequent additions.
