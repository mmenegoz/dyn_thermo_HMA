#!/bin/sh
#SBATCH --time 06:00:00 --mem 5gb
#SBATCH --ntasks 1
#SBATCH --partition zen16
#SBATCH --error=/home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/IPSL_mon_to_fullnetcdf-%j.err
#SBATCH --output=/home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/IPSL_mon_to_fullnetcdf-%j.out

set -vx

#for exp in historical ; do
#for exp in hist-nat ; do
#for exp in hist-nat hist-aer hist-GHG ; do
#for exp in ssp119 ssp126 ssp245 ssp370 ssp460 ssp585 ; do
for exp in ssp585 ; do
  echo $exp
  #for var in zg ua va ; do
  #for var in uas vas ; do
  for var in psl ; do
  #for var in tas ; do
  #for var in snc ; do
  #for var in clt ; do
	echo $var
  	#for line in r13i1p1f1; do
  	#for line in $(cat /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/member.txt); do
  	#for line in $(cat /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/member_damip.txt); do
  	#for line in r4i1p1f1 r5i1p1f1 ; do
        for line in $(cat /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/member_scenariomip.txt); do
      		echo "$line"
      		python3 /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/IPSL_mon_to_fullnetcdf.py ${line} ${exp} ${var}
  	done
  done
done
