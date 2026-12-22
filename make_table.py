#!/usr/bin/env python3
"""Table of all test cases: largest difference between the forces printed by a run with several MPI ranks and the forces
printed by the run with one MPI rank (all atoms; at the first MD step, where the positions are identical, and over all
printed MD steps), and the same for the positions of all printed steps."""
import glob
import os
import sys

import numpy as np

HARTREE_PER_BOHR_IN_MEV_PER_ANGSTROM = 51422.0674
SAME_FORCE_MEV_PER_ANGSTROM = 1.0e-3
VERSIONS = (("current_master", "current master"), ("pull_request", "this pull request"))


def xyz_numbers(folder, kind):
    """all numbers of the columns 2-4 of the atom lines of the file *-<kind>-1.xyz, or None"""
    files = glob.glob(f"{folder}/*-{kind}-1.xyz")
    if len(files) != 1:
        return None
    rows = [line.split()[1:4] for line in open(files[0]) if len(line.split()) >= 4 and "=" not in line]
    return np.array(rows, dtype=float)


def number_of_atoms(folder):
    return int(open(glob.glob(f"{folder}/*-frc-1.xyz")[0]).readline())


cases = sorted(d for d in os.listdir(".") if os.path.isdir(d) and glob.glob(f"{d}/*.inp"))
lines, count = [], {label: [0, 0, 0] for _, label in VERSIONS}
for case in cases:
    for n in (2, 4, 8):
        cells = [case.replace("_", " "), str(n)]
        for folder, label in VERSIONS:
            one, many = xyz_numbers(f"{case}/{folder}/np1", "frc"), xyz_numbers(f"{case}/{folder}/np{n}", "frc")
            pos_one, pos_many = xyz_numbers(f"{case}/{folder}/np1", "pos"), xyz_numbers(f"{case}/{folder}/np{n}", "pos")
            count[label][2] += 1
            if one is None or many is None or one.shape != many.shape:
                cells += ["not run", "", ""]
                continue
            natom = number_of_atoms(f"{case}/{folder}/np1")
            difference = np.abs(one - many).max() * HARTREE_PER_BOHR_IN_MEV_PER_ANGSTROM
            first_step = np.abs(one[:natom] - many[:natom]).max() * HARTREE_PER_BOHR_IN_MEV_PER_ANGSTROM
            count[label][0] += first_step < SAME_FORCE_MEV_PER_ANGSTROM
            count[label][1] += difference < SAME_FORCE_MEV_PER_ANGSTROM
            cells += [f"{first_step:.4f}", f"{difference:.4f}", f"{np.abs(pos_one - pos_many).max():.1e}"]
        lines.append("| " + " | ".join(cells) + " |")

with open("table_all_cases.md", "w") as f:
    f.write("Largest difference to the run with one MPI rank, over all atoms: of the printed forces in meV/Angstrom at the first "
            "MD step (identical positions) and over all printed MD steps, and of the printed positions in Angstrom over all "
            "printed MD steps.\n\n")
    f.write("| case | MPI ranks | " + " | ".join(f"{label}: forces, first step | {label}: forces, all steps | {label}: positions"
                                                 for _, label in VERSIONS) + " |\n")
    f.write("|---" * 8 + "|\n" + "\n".join(lines) + "\n\n")
    for _, label in VERSIONS:
        f.write(f"{label}: {count[label][0]} of {count[label][2]} runs with several MPI ranks print the forces of the run with "
                f"one MPI rank at the first MD step, {count[label][1]} of {count[label][2]} at all printed MD steps "
                f"(difference below {SAME_FORCE_MEV_PER_ANGSTROM} meV/Angstrom).\n\n")
print(open("table_all_cases.md").read())
