# Star Trek Into Darkness

**World:** [Star Trek (2009–2016 trilogy)](../README.md)

**Author:** J. Abrams.

**Type:** Film

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

Admiral Marcus awakens Khan and uses him to prepare for war. Khan places his associates in torpedoes, attacks the Federation leadership and kills Pike. Kirk refuses to carry out a remote execution and cooperates with Khan against Marcus' warship, after which Khan betrays the crew. Kirk dies from radiation while saving the Enterprise. McCoy and Spock use Khan's blood to repair his body, and Khan returns to stasis.

## UWI contour

```
M[star_trek]
H[marcus] -> H[khan][awakened]
H[khan] -> !H[pike]
H[kirk] -> MAY?(!H[khan]) = FALSE
H[marcus] -> MAY?(!H[enterprise_crew])
H[kirk] -> !H[kirk][radiation]
W/O[khan_blood] -> +H[kirk][restored]
(H[kirk][original] = H[kirk][restored]) = UNKNOWN
TRANSMIT?(H[khan].U,H[kirk][restored].U) = FALSE
REVERSIBLE?(W/E[spock].U@t[1],W/E[spock].U@t[0]) = FALSE
```

## Contribution to the overall stress test

Adds the rejection of extrajudicial destruction, the death and restoration of Kirk and the difference in the biological action of Khan's blood and transfer `U`.

## Differences from other sources

— none
