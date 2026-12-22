# CP2K: forces of molecules with a virtual site on several MPI ranks

Benchmark for the CP2K pull request "Virtual sites: correct printed forces on more than one MPI rank" (CP2K issue 2718).

A virtual site is a particle without mass whose position follows three atoms of its molecule, e.g. the charge site M of
TIP4P water (`&MOTION &CONSTRAINT &VIRTUAL_SITE`). After every force calculation CP2K moves the force on the virtual
site to these three atoms. In the current CP2K master every MPI rank does this only for the molecules assigned to it,
although every rank holds the forces on all atoms. The forces that CP2K prints (trajectory file of the forces,
`FORCE_EVAL / PRINT / FORCES`) are those of the first rank: for all molecules of the other ranks the force on the
virtual site is still on the virtual site and missing on the three atoms. The MD trajectory itself is not affected,
because the integrator on every rank uses only the forces on its own atoms.

## Test set

Fixed before the runs (`make_inputs.py`), 10 cases, each with 1, 2, 4 and 8 MPI ranks:

- TIP4P water with 2 (the CP2K regtest `Fist/regtest-5/water_tip4p.inp`), 8, 27, 64 and 216 molecules, 10 MD steps,
- the other five CP2K regtests with a virtual site: `Fist/regtest-pol/H2O-dimer-dangchang.inp`,
  `H2O-dimer-dangchang-2.inp`, `H2OandI-dangchang.inp` (polarisable water) and `xTB/regtest-1/fhpot.inp`,
  `ghost_md.inp` (tight binding), with the forces printed at every MD step.

A run with several MPI ranks counts as correct when all printed forces (all atoms, all MD steps) agree with the run on
one MPI rank within 0.001 meV/Å. The table also gives the comparison at the first MD step alone, where all runs have
identical positions.

## Result

Example, the CP2K regtest `Fist/regtest-5/water_tip4p.inp` (two TIP4P molecules), forces of the second molecule at the
first MD step in eV/Å:

| | F_x | F_y | F_z |
|---|---|---|---|
| oxygen, 1 MPI rank (current master and pull request) | 0.2950 | −0.2530 | −0.1789 |
| oxygen, 2 MPI ranks, current master | 0.0916 | −0.0629 | −0.0300 |
| oxygen, 2 MPI ranks, pull request | 0.2950 | −0.2530 | −0.1789 |
| virtual site, 1 MPI rank (current master and pull request) | 0.0000 | 0.0000 | 0.0000 |
| virtual site, 2 MPI ranks, current master | 0.2733 | −0.2555 | −0.2001 |
| virtual site, 2 MPI ranks, pull request | 0.0000 | 0.0000 | 0.0000 |

All 30 runs with several MPI ranks (10 cases with 2, 4 and 8 ranks):

| | current master | pull request |
|---|---|---|
| forces of the first MD step agree with the run on one MPI rank | 0 of 30 | 30 of 30 |
| forces of all printed MD steps agree with the run on one MPI rank | 0 of 30 | 24 of 30 |
| largest force difference at the first MD step | 3.7 eV/Å | 0 |

The six runs that do not agree at all MD steps are the two tight-binding regtests (`fhpot`, `ghost_md`) with 2, 4 and 8
ranks. There the positions depend slightly on the number of MPI ranks, in both builds alike (by up to 2·10⁻⁵ Å after 10
steps), so the forces of later steps differ by up to 0.1 meV/Å. At the first MD step, where the positions are identical,
they agree. The cause is not the virtual-site code but the pair potential between the virtual sites of these two inputs
(`&XTB &NONBONDED &GENPOT`), whose force comes from a numerical derivative (separate issue). With the current master the
difference in these two cases is 1.1 and 3.1 eV/Å.

The positions of the classical cases are identical for all numbers of MPI ranks in both builds: the trajectory was
never affected.

The table of all test cases is [table_all_cases.md](table_all_cases.md) (`make_table.py`).

## Files

- `make_inputs.py <CP2K source tree>`: writes the inputs of all cases.
- `run_cases.sh`: runs all cases with one CP2K build; outputs in `<case>/<current_master|pull_request>/np<ranks>/`.
- `make_table.py`: compares the printed forces and positions with the run on one MPI rank.
- `versions.txt`: commits of the two CP2K builds.
