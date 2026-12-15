#!/bin/sh
#SBATCH --time 02:00:00 --mem 5gb
#SBATCH --ntasks 1
#SBATCH --partition zen16
#SBATCH --error=/home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/IPSL_cdo_extract_z500_grid-%j.err
#SBATCH --output=/home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/IPSL_cdo_extract_z500_grid-%j.out

set -vx

rep=/bdd/CMIP6/CMIP/IPSL/IPSL-CM6A-LR/
#rep=/bdd/CMIP6/DAMIP/IPSL/IPSL-CM6A-LR
#rep=/bdd/CMIP6/ScenarioMIP/IPSL/IPSL-CM6A-LR/
#rep_data=/data/mmenegoz/Analog
#for exp in hist-GHG  hist-aer  hist-nat ; do
#for exp in ssp119 ssp126 ssp245 ssp370 ssp460 ssp585 ; do
for exp in historical ; do
#rep_data=/data/mmenegoz/Analog/ScenarioMIP/${exp}
rep_data=/data/mmenegoz/Analog/DAMIP/${exp}
#rep_data=/data/mmenegoz/Analog/CMIP
mkdir -p $rep_data
echo $exp
#for var in psl tas;do
#for var in pr;do
#for var in snc;do
#for var in zg; do
for var in ua va zg; do
#for var in ua va ; do
echo $var
for member in $(cat member_damip.txt);do
#for member in $(cat member_scenariomip.txt);do
#for member in $(cat member.txt);do
echo $member
#ls ${rep}/${exp}/${member}/Amon/${var}/gr/latest/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012.nc
cdo sellonlatbox,-180,180,-90,90 -sellevel,50000  ${rep}/${exp}/${member}/Amon/${var}/gr/latest/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012_shifted_tmp.nc
ncwa -a plev ${rep_data}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012_shifted_tmp.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012_shifted.nc
rm -f ${rep_data}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012_shifted_tmp.nc

#cdo sellonlatbox,-180.,180.,0.,90. ${rep}/${exp}/${member}/Amon/${var}/gr/latest/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_201501-210012.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_201501-210012_shifted.nc
#cdo sellonlatbox,-180,180,-90,90 ${rep}/${exp}/${member}/Amon/${var}/gr/latest/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_${exp}_${member}_gr_185001-202012_shifted.nc
#cdo sellonlatbox,-180,180,-90,90 ${rep}/${member}/LImon/${var}/gr/latest/${var}_LImon_IPSL-CM6A-LR_historical_${member}_gr_185001-201412.nc ${rep_data}/${var}_LImon_IPSL-CM6A-LR_historical_${member}_gr_185001-201412_shifted.nc
done
done
done
