#!/bin/bash
# Every case folder with 1, 2, 4 and 8 MPI ranks (1 thread), outputs in <case>/<TAG>/np<n>/.
# Usage: I=<CP2K install> TAG=<name> [RANKS="1 2 4 8"] ./run_cases.sh      (run in the folder that holds the case folders)
module --force purge; module load DefaultModules toolchain/foss/2025b
export LD_LIBRARY_PATH=/opt/software/pc2/EB-SW/software/GMP/6.3.0-GCCcore-14.3.0/lib:$LD_LIBRARY_PATH
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
source $I/cp2k_env
TOP=$PWD
for case in $(ls -d */ | tr -d /); do
  for n in ${RANKS:-1 2 4 8}; do
    R=$TOP/$case/$TAG/np$n
    [ -f $R/output.out ] && continue
    mkdir -p $R; cd $R; cp $TOP/$case/*.* .
    nice -n 10 mpirun --bind-to none -n $n $I/bin/cp2k.psmp -i $case.inp -o output.out > stdout 2>&1
    echo "$case $TAG np$n exit $? steps $(grep -c "ENERGY|" output.out)"
  done
done
echo CLAUDE_VSITE_DONE $TAG
