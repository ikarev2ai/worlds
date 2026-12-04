# Endymion

**World:** [Hyperion](../README.md)

**Author:** Dan Simmons

**Type:** Book

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

274 years after the Fall, the Catholic Church and its military force Pax offer functional immortality through a cruciform parasite. Martin Silenus instructs Raul Endymion to rescue Aeneas emerging from the Tombs of Time. Raul, Aenea and android A. Bettic flee through restored long-range battles through the worlds of the former Tethys River; Shrike protects Aeneas from Pax's forces.

Captain Father Federico de Soya pursues fugitives on a ship whose passage requires his death and subsequent resurrection. Each restoration of the body does not prove the preservation of the former carrier. Radamant Nemes turns out to be an inhuman agent of the Technokernel and kills the carriers without death during the transition. De Soya gradually changes his understanding of what is happening and helps Aenea. In the finale, she reaches the Old Earth, transported by an unknown force into the Magellanic Cloud.

## UWI contour

```
M[hyperion]
H[raul] <> H[aenea] -> ~H[raul].U
[H[raul],H[aenea],A[bettik]] <> D[farcasters]
[H[raul],H[aenea],A[bettik]] <> W/P[1..n]
H[desoya]@t[0] -> !H[desoya] -> +H[desoya][restored]@t[1]
(H[desoya] = H[desoya][restored]) = UNKNOWN
TRANSMIT?(H[desoya].U,H[desoya][restored].U) = FALSE
A[core] -> +A[nemes]
A[nemes] -> !H[1..n]
H[desoya] <> H[aenea] -> ~H[desoya].U
```

## Contribution to the overall stress test

Transfers the local resurrection of the bikur to the Pax Mass Institution, Adds the serial death and recovery of de Soya, A new synthetic outline of Nemes and a change in the understanding of the persecutor through contact with the pursued carrier.

## Differences from other sources

The destruction of long-range fighters in the Fall of Hyperion did not completely destroy the Technokernel. Endymion shows its latent influence on the church and individual restored passages. General synthesis does not consider the Fall to be the destruction of all carriers of the Technokernel.
