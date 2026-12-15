# dyn_thermo_HMA

Forced circulation changes explains a substantial fraction of the anthropogenic warming in High Mountain Asia
Martin Ménégoz, María Santolaria-Otín, Laurent Terray, Mickaël Lalande, Javier García-Serrano, Guillaume Gastineau.
Article submitted in December 2026

This folder contains:
* This *README.md*
* The repository *Figures*
* The repository *Computing_analogs*

# Computing analogs:

* **For the model:**

* 1 Shifting grid: IPSL-CM6A-LR has a longitude grid from 0 to 360, in order to easily select different domains (see domain.py), it is necessary to shifted to grid from -180 to 180
  ```IPSL_cdo_shifting_grid.sh```
