# Star Trek

**World:** [Star Trek (2009–2016 trilogy)](../README.md)

**Author:** J. Abrams.

**Type:** Film

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

After the death of Romulus, Nero and Spock travel back in time and create an alternate story. Nero kills Kirk's father and later destroys Vulcan with red matter. Young Kirk comes into conflict with Spock, but the crew of the Enterprise unites and stops the Narada. Spock from the original story meets his young self and helps him choose his own path.

## UWI contour

```
M[star_trek]
E[nero]@M[prime]@t[future] -> E[nero]@M[kelvin]@t[past]
E[spock_prime]@M[prime]@t[future] -> E[spock_prime]@M[kelvin]@t[past]
E[nero] <> W/O[narada,red_matter] -> !W/P[vulcan] + !E[1..n]
E[spock_prime] <> H[kirk] + E[spock] -> ~H[kirk].U + ~E[spock].U
ACCESS?(E[spock_prime],E[spock].U) = FALSE
H[kirk] + E[spock] -> !W/O[narada] + !E[nero]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
```

## Contribution to the overall stress test

Introduces the branching of history, the irreversible destruction of Vulcan and the difference between the carriers of the two versions of Spock without external comparison `U`.

## Differences from other sources

— none
