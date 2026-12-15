#!/bin/sh
#SBATCH --time 01:00:00 --mem 2gb
#SBATCH --ntasks 1
#SBATCH --partition zen16
#SBATCH --error=/data/mmenegoz/Analog/parallel_jobs/slurm_LINE_MONTH_MIP_EXP_VAR-%j.err
#SBATCH --output=/data/mmenegoz/Analog/parallel_jobs/slurm_LINE_MONTH_MIP_EXP_VAR-%j.out

set -evx

echo Launching IPSL_dyn_adj_2fields_deser2016_NH_Nalarge.py LINE MONTH EXP VAR MIP

#python3 /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/IPSL_dyn_adj_2fields_deser2016_NH_Nalarge_Ns20.py LINE MONTH EXP VAR MIP
python3 /home/mmenegoz/travaux_martin/Analog/ClimAnag/Scripts/IPSL_dyn_adj_2fields_deser2016_NH_Nalarge.py LINE MONTH EXP VAR MIP
