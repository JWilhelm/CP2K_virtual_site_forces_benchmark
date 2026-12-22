Largest difference to the run with one MPI rank, over all atoms: of the printed forces in meV/Angstrom at the first MD step (identical positions) and over all printed MD steps, and of the printed positions in Angstrom over all printed MD steps.

| case | MPI ranks | current master: forces, first step | current master: forces, all steps | current master: positions | this pull request: forces, first step | this pull request: forces, all steps | this pull request: positions |
|---|---|---|---|---|---|---|---|
| TIP4P 216 molecules | 2 | 1541.7057 | 1621.2531 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 216 molecules | 4 | 1413.6775 | 1532.8194 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 216 molecules | 8 | 1541.7057 | 1621.2531 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 27 molecules | 2 | 1185.1898 | 1400.4657 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 27 molecules | 4 | 1185.1898 | 1400.4657 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 27 molecules | 8 | 1185.1898 | 1400.4657 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 2 molecules | 2 | 273.2753 | 273.2753 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 2 molecules | 4 | 273.2753 | 273.2753 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 2 molecules | 8 | 273.2753 | 273.2753 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 64 molecules | 2 | 1489.4511 | 1489.4511 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 64 molecules | 4 | 1489.4511 | 1489.4511 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 64 molecules | 8 | 1360.9713 | 1374.1832 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 8 molecules | 2 | 937.7792 | 962.8034 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 8 molecules | 4 | 937.7792 | 962.8034 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| TIP4P 8 molecules | 8 | 937.7792 | 962.8034 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| regtest H2O-dimer-dangchang | 2 | 288.1739 | 288.1739 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| regtest H2O-dimer-dangchang | 4 | 288.1739 | 288.1739 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| regtest H2O-dimer-dangchang | 8 | 288.1739 | 288.1739 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| regtest H2O-dimer-dangchang-2 | 2 | 288.1739 | 288.1739 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| regtest H2O-dimer-dangchang-2 | 4 | 288.1739 | 288.1739 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| regtest H2O-dimer-dangchang-2 | 8 | 288.1739 | 288.1739 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| regtest H2OandI-dangchang | 2 | 3748.7441 | 3776.9863 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| regtest H2OandI-dangchang | 4 | 3748.7441 | 3776.9863 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| regtest H2OandI-dangchang | 8 | 3748.7441 | 3776.9863 | 0.0e+00 | 0.0000 | 0.0000 | 0.0e+00 |
| regtest fhpot | 2 | 1121.3933 | 1121.3933 | 1.7e-05 | 0.0000 | 0.0130 | 1.7e-05 |
| regtest fhpot | 4 | 1121.3933 | 1121.3933 | 1.1e-05 | 0.0000 | 0.1028 | 1.1e-05 |
| regtest fhpot | 8 | 1121.3933 | 1121.3933 | 1.1e-05 | 0.0000 | 0.1028 | 1.1e-05 |
| regtest ghost md | 2 | 3119.3933 | 3119.3933 | 9.9e-07 | 0.0000 | 0.0100 | 9.9e-07 |
| regtest ghost md | 4 | 3119.3933 | 3119.3933 | 2.3e-06 | 0.0000 | 0.0598 | 2.3e-06 |
| regtest ghost md | 8 | 3119.3933 | 3119.3933 | 3.3e-06 | 0.0000 | 0.0349 | 3.3e-06 |

current master: 0 of 30 runs with several MPI ranks print the forces of the run with one MPI rank at the first MD step, 0 of 30 at all printed MD steps (difference below 0.001 meV/Angstrom).

this pull request: 30 of 30 runs with several MPI ranks print the forces of the run with one MPI rank at the first MD step, 24 of 30 at all printed MD steps (difference below 0.001 meV/Angstrom).

