# dyn_thermo_HMA

#### Forced circulation changes explains a substantial fraction of the anthropogenic warming in High Mountain Asia

Martin Ménégoz, María Santolaria-Otín, Laurent Terray, Mickaël Lalande, Javier García-Serrano, Guillaume Gastineau.

Article submitted in December 2026

This folder contains:
* This *README.md*
* The repository *Figures*
* The repository utils, that includes functions needed in the plotting scripts.
* The conda environment file environment.yml that can be used to build the python environment required to make the figures
* The repository *Computing_analogs*. The method used to compute analogs for both the model and the observations is described below.

# Computing analogs:

* **For the model:**

1. Shifting grid: IPSL-CM6A-LR has a longitude grid from 0 to 360, in order to easily select different domains (see domain.py), it is necessary to shifted to grid from -180 to 180. Launch the following cdo script, for the surface pressure variable (psl) and your variable (e.g. temperature):

`IPSL_cdo_shifting_grid.sh`

3.  Launch the dynamical adjustment, based on Deser et al. (2016):

- Either for one simulation, one variable and one month:

`python IPSL_dyn_adj_2fields_deser2016_MA_Nalarge.py MEMBER MONTH EXP VAR MIP`

- Either in parallel for different months/variables/scenarios/ensemble member, using the standard script job_analog.sh embedded in the general script:

`lance_analogs_parallel.sh` (modifying the list of member/month/exp/var/mip names in the script)

4. Merge the monthly dynamical contributions in one netcdf:

- Either for one experiment:

`python IPSL_mon_to_fullnetcdf.py MEMBER EXP VAR`

- Either for an ensemble of experiments:

`job_mon_to_fullnetcdf.sh` (modifying the list of member/month/exp/var/mip names in the script)

5. Compute the residual anomalies, original pressure/temperature files minus dynamical contribution:

- Either for one file:

`python IPSL_total_residual_component_fullnetcdf.py VAR MEMBER EXP`

- Either for an ensemble of files:

`job_total_residual_component_fullnetcdf.sh` (modifying the list of member/month/exp/var/mip names in the script)

* **For the observations:**
