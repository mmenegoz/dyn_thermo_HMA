#!/bin/bash

rep=/data/mmenegoz/Analog/parallel_jobs
mkdir -p $rep
#mip=CMIP
#mip=DAMIP
mip=ScenarioMIP
#for var in pr ; do
#for var in tas ; do
#for var in snc ; do
#for var in clt ; do
#for var in zg ; do
#for var in ua va zg ; do
#for var in va ; do
#for var in uas ; do
#for var in vas ; do
#for var in uas vas ; do
for var in psl ; do
  echo $var
  #for exp in historical ; do
  #for exp in hist-nat ; do
  #for exp in hist-aer hist-nat hist-GHG; do
  #for exp in ssp119 ssp126 ssp245 ssp370 ssp460 ssp585 ; do
  for exp in ssp585 ; do
    echo $exp
    #for line in r13i1p1f1; do
    #for line in $(cat /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/member.txt); do
    #for line in $(cat /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/member_damip.txt); do
    for line in $(cat /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/member_scenariomip.txt); do
    #for line in r4i1p1f1 r5i1p1f1 ; do
      for month in 1 2 3 4 5 6 7 8 9 10 11 12; do
      #for month in 1 2 ; do
        echo "$month"
        sed -e "s/LINE/$line/g" -e "s/MONTH/$month/g" -e "s/EXP/$exp/g" -e "s/VAR/$var/g" -e "s/MIP/$mip/g" job_analog.sh > $rep/job_parallel_${var}_${exp}_${line}_${month}_${mip}.sh
        sbatch $rep/job_parallel_${var}_${exp}_${line}_${month}_${mip}.sh
      done
    done
  done
done
