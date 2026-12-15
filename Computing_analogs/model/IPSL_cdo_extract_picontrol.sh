#!/bin/sh
#SBATCH --time 02:00:00 --mem 5gb
#SBATCH --ntasks 1
#SBATCH --partition zen16
#SBATCH --error=/home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/IPSL_cdo_extract_picontrol-%j.err
#SBATCH --output=/home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/IPSL_cdo_extract_picontrol-%j.out

set -vx

rep=/bdd/CMIP6/CMIP/IPSL/IPSL-CM6A-LR/piControl/r1i1p1f1/Amon
rep_data=/data/mmenegoz/Analog/CONTROL
#mkdir -p $rep_data
for var in clt; do
#for var in uas vas; do
echo $var
cdo sellonlatbox,-180,180,-90,90 ${rep}/${var}/gr/latest/${var}_Amon_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-234912.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-234912_shifted.nc
ncks -d time,1850-01-01,2014-12-31 ${rep_data}/${var}_Amon_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-234912_shifted.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-201412_shifted.nc
#cdo sellonlatbox,-180,180,-90,90 -sellevel,50000 ${rep}/${var}/gr/latest/${var}_Amon_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-234912.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-234912_shifted.nc
#ncks -d time,1850-01-01,2014-12-31 ${rep_data}/${var}_Amon_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-234912_shifted.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-201412_shifted_tmp.nc
#ncwa -a plev ${rep_data}/${var}_Amon_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-201412_shifted_tmp.nc ${rep_data}/${var}_Amon_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-201412_shifted.nc
#rm -f *tmp.nc
done
