#!/bin/sh
#SBATCH --time 06:00:00 --mem 10gb
#SBATCH --ntasks 1
#SBATCH --partition zen16
#SBATCH --error=/home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/IPSL_cdo_shifting_grid-%j.err
#SBATCH --output=/home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/IPSL_cdo_shifting_grid-%j.out

set -vx

#rep=/bdd/CMIP6/CMIP/IPSL/IPSL-CM6A-LR/historical
#rep=/bdd/CMIP6/DAMIP/IPSL/IPSL-CM6A-LR/
#rep=/data/mmenegoz/Analog/DAMIP/
rep=/bdd/CMIP6/ScenarioMIP/IPSL/IPSL-CM6A-LR/
#rep_data=/data/mmenegoz/Analog
#for exp in hist-GHG  hist-aer  hist-nat ; do
#for exp in  hist-nat ; do
#for exp in ssp119 ssp126 ssp245 ssp370 ssp460 ssp585 ; do
for exp in ssp585 ; do
echo $exp
rep_data=/data/mmenegoz/Analog/ScenarioMIP/${exp}
#rep_data=/data/mmenegoz/Analog/CMIP/
#rep_data=/data/mmenegoz/Analog/DAMIP/
mkdir -p $rep_data
#for var in psl tas;do
#for var in pr;do
#for var in snc;do
#for var in ua va zg; do
#for var in clt ; do
for var in uas vas ; do
#for member in $(cat member.txt); do
#for member in r5i1p1f1 r4i1p1f1 ; do
#for member in $(cat member_damip.txt);do
for member in $(cat member_scenariomip.txt);do
echo $member
#cdo -sellonlatbox,-180,180,-90,90 ${rep}/${member}/Amon/${var}/gr/latest/${var}_Amon_IPSL-CM6A-LR_historical_${member}_gr_185001-201412.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_historical_${member}_gr_185001-201412_shifted.nc
#cdo sellevel,50000 -sellonlatbox,-180,180,-90,90 ${rep}/${member}/Amon/${var}/gr/latest/${var}_Amon_IPSL-CM6A-LR_historical_${member}_gr_185001-201412.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_historical_${member}_gr_185001-201412_shifted.nc
#cdo sellevel,50000 ${rep}/${exp}/${member}/Amon/${var}/gr/latest/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_201501-210012.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_201501-210012.nc
#cdo sellonlatbox,-180,180,-90,90 ${rep_data}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_201501-210012.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_201501-210012_shifted.nc
cdo sellonlatbox,-180,180,-90,90 ${rep}/${exp}/${member}/Amon/${var}/gr/latest/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_201501-210012.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_201501-210012_shifted.nc
#cdo sellonlatbox,-180,180,-90,90 ${rep}/${exp}/${member}/Amon/${var}/gr/latest/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012_shifted.nc
#cdo sellonlatbox,-180,180,-90,90 ${rep}/${exp}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012.nc ${rep_data}/${exp}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012_shifted.nc
#cdo sellonlatbox,-180,180,-90,90 ${rep}/${member}/LImon/${var}/gr/latest/${var}_LImon_IPSL-CM6A-LR_historical_${member}_gr_185001-201412.nc ${rep_data}/${var}_LImon_IPSL-CM6A-LR_historical_${member}_gr_185001-201412_shifted.nc
done
done
done
#To exclude the plev dimension.
#for file in ${rep_data}/zg*shifted.nc ${rep_data}/ua*shifted.nc ${rep_data}/va*shifted.nc ; do  echo $file; ncwa -a plev $file ${file}_tmp; mv -f ${file}_tmp $file; done
