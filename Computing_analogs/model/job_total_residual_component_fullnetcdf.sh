#!/bin/sh
#SBATCH --time 06:00:00 --mem 10gb
#SBATCH --ntasks 1
#SBATCH --partition zen16
#SBATCH --error=/home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/total_residual_component-%j.err
#SBATCH --output=/home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/total_residual_component-%j.out

set -vx

#for var in snc;do
#for exp in hist-aer hist-GHG hist-nat ; do
#for exp in ssp119 ssp126 ssp245 ssp370 ssp460 ssp585 ; do
for exp in ssp585 ; do
#for exp in historical ; do
  for var in psl ;do
  #for var in uas vas psl ;do
  #for var in uas vas ;do
  #for var in zg ua va ;do
  #for var in tas ;do
  #for var in snc ;do
  #for var in clt ;do
  #for var in pr ; do
    for member in $(cat /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/member_scenariomip.txt);do
    #for member in $(cat /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/member_damip.txt);do
    #for member in $(cat /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/member.txt);do
      echo $member
      echo $var
      echo $exp
      python IPSL_total_residual_component_fullnetcdf.py ${var} ${member} ${exp}
    done
  done
done
