#!/usr/bin/env python3
"""Inputs of the test "forces of molecules with a virtual site, printed with 1, 2, 4 and 8 MPI ranks".
TIP4P water (force field and constraints of the CP2K regtest tests/Fist/regtest-5/water_tip4p.inp) with 2, 8, 27, 64 and
216 molecules on a cubic lattice with random orientations (fixed seed), 10 MD steps (NVE), forces printed at every step.
The other regtests of CP2K with a virtual site are copied by run_cases.sh. The set of cases is fixed here, before any run.
Usage: make_inputs.py <CP2K source tree>"""
import os
import sys

import numpy as np

CP2K = sys.argv[1]
regtest = open(os.path.join(CP2K, "tests/Fist/regtest-5/water_tip4p.inp")).read()
R_OH, ANGLE_HOH, R_OM = 0.9572, np.radians(104.52), 0.15  # Angstrom; the M site is placed by the constraint in the first step
SPACING = 3.2  # Angstrom between neighbouring molecules
rng = np.random.default_rng(20261222)


def random_rotation():
    q, r = np.linalg.qr(rng.normal(size=(3, 3)))
    return q * np.sign(np.diag(r))


for n_side, n_molecules in ((0, 2), (2, 8), (3, 27), (4, 64), (6, 216)):
    name = f"TIP4P_{n_molecules}_molecules"
    os.makedirs(name, exist_ok=True)
    if n_molecules == 2:  # the regtest itself
        for folder, file in (("sample_psf", "water_tip4p.psf"), ("sample_pdb", "water_tip4p.pdb")):
            open(os.path.join(name, file), "w").write(open(os.path.join(CP2K, "tests/Fist", folder, file)).read())
        box = 40.0
    else:
        box = n_side * SPACING
        molecule = np.array([[0.0, 0.0, 0.0], [R_OH * np.sin(ANGLE_HOH / 2), 0.0, R_OH * np.cos(ANGLE_HOH / 2)],
                             [-R_OH * np.sin(ANGLE_HOH / 2), 0.0, R_OH * np.cos(ANGLE_HOH / 2)], [0.0, 0.0, R_OM]])
        pdb = ["CRYST1%9.3f%9.3f%9.3f  90.00  90.00  90.00 P 1           1" % (box, box, box)]
        psf_atoms, bonds, angles = [], [], []
        imol = 0
        for i in range(n_side):
            for j in range(n_side):
                for k in range(n_side):
                    xyz = molecule @ random_rotation().T + SPACING * (np.array([i, j, k]) + 0.5)
                    first = 4 * imol + 1
                    for iatom, (kind, element, charge, mass) in enumerate((("OW", "O", 0.0, 15.999), ("HW", "H", 0.52, 1.008),
                                                                           ("HW", "H", 0.52, 1.008), ("MW", "H", -1.04, 0.0))):
                        pdb.append("ATOM  %5d  %-3s TIP4X%4d    %8.3f%8.3f%8.3f  1.00  0.00           %s"
                                   % (first + iatom, kind, imol, *xyz[iatom], element))
                        psf_atoms.append("%10d MOL1     %-8d TIP      %-7s %-7s %9.6f %13.3f           0"
                                         % (first + iatom, imol + 1, kind, kind, charge, mass))
                    bonds += [first, first + 1, first, first + 2, first + 3, first + 1, first + 3, first + 2, first + 3, first]
                    angles += [first + 1, first, first + 2]
                    imol += 1
        with open(os.path.join(name, "water_tip4p.pdb"), "w") as f:
            f.write("\n".join(pdb) + "\nEND\n")
        with open(os.path.join(name, "water_tip4p.psf"), "w") as f:
            f.write("PSF EXT\n\n         1 !NTITLE\n   TIP4P water\n\n%10d !NATOM\n" % len(psf_atoms) + "\n".join(psf_atoms) + "\n\n")
            for title, numbers, per_line in (("!NBOND", bonds, 8), ("!NTHETA", angles, 9)):
                f.write("%10d %s\n" % (len(numbers) // (2 if title == "!NBOND" else 3), title))
                for start in range(0, len(numbers), per_line):
                    f.write("".join("%10d" % number for number in numbers[start:start + per_line]) + "\n")
                f.write("\n")
            for title in ("!NPHI", "!NIMPHI", "!NDON", "!NACC", "!NNB"):
                f.write("%10d %s\n\n" % (0, title))
    text = regtest.replace("../sample_psf/", "").replace("../sample_pdb/", "").replace("PROJECT water_tip4p", "PROJECT " + name)
    text = text.replace("STEPS 200", "STEPS 10").replace("MD 2\n", "MD 1\n").replace("ABC 40.000 40.000 40.000", f"ABC {box:.3f} {box:.3f} {box:.3f}")
    if n_molecules != 2:  # periodic box: Ewald sum and a cutoff below half the box
        text = text.replace("EWALD_TYPE NONE", "EWALD_TYPE SPME").replace("RCUT_NB 12.0", f"RCUT_NB {min(9.0, box / 2 - 0.1):.1f}")
    for old in ("PROJECT " + name, "STEPS 10", "MD 1\n", f"ABC {box:.3f}"):
        assert old in text, old
    open(os.path.join(name, name + ".inp"), "w").write(text)
    print(name)

# the other regtests of CP2K with a virtual site, with the forces printed at every MD step
FORCE_PRINT = "    &FORCES ON\n      FORMAT XYZ\n    &END FORCES\n"
for regtest_input in ("Fist/regtest-pol/H2O-dimer-dangchang.inp", "Fist/regtest-pol/H2O-dimer-dangchang-2.inp",
                      "Fist/regtest-pol/H2OandI-dangchang.inp", "xTB/regtest-1/fhpot.inp", "xTB/regtest-1/ghost_md.inp"):
    name = "regtest_" + os.path.basename(regtest_input)[:-4]
    os.makedirs(name, exist_ok=True)
    text = open(os.path.join(CP2K, "tests", regtest_input)).read()
    for line in text.splitlines():  # files the input reads
        words = line.split()
        if len(words) == 2 and words[0].endswith("FILE_NAME") and words[1].startswith("../"):
            source = os.path.join(CP2K, "tests", os.path.dirname(regtest_input), words[1])
            open(os.path.join(name, os.path.basename(words[1])), "w").write(open(source).read())
            text = text.replace(words[1], os.path.basename(words[1]))
    start, end = text.index("&MOTION"), text.index("&END MOTION")
    motion = text[start:end]
    if "&FORCES" not in motion:
        if "\n  &PRINT\n" in motion:
            motion = motion.replace("\n  &PRINT\n", "\n  &PRINT\n" + FORCE_PRINT)
        else:
            motion += "  &PRINT\n" + FORCE_PRINT + "  &END PRINT\n"
    open(os.path.join(name, name + ".inp"), "w").write(text[:start] + motion + text[end:])
    print(name)
