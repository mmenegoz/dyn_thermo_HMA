'''
#for var in snc;do
for var in tas psl;do
#for var in pr ; do
for member in $(cat member.txt);do
python IPSL_total_residual_component_fullnetcdf.py ${var} ${member}
done
done
'''
import sys
sys.path.insert(1, '/home/mmenegoz/travaux_martin/Analog/ClimAnag/')
import climbasis as climb
import domain as dom
import dynad as dyn
from climbasis import *


##Loading field of anomalies from dynamical adjustement---------------

variableD=sys.argv[1]
memberD=sys.argv[2]
exp=sys.argv[3]
#variableD='psl'
#memberD='r1i1p1f1'

#if variableD=='psl':
#    expname='IPSL-CM6A-LR.'+exp+'.1850.2014.psl.MA.'+'uas'+'.MA.150.100.50' # psl is already computed in uas computing
#else:
#expname='IPSL-CM6A-LR.'+exp+'.2015.2100.psl.MA.'+variableD+'.HMA.150.100.50'
expname='IPSL-CM6A-LR.'+exp+'.2015.2100.psl.MA.'+variableD+'.NH.150.100.50'
#expname='IPSL-CM6A-LR.'+exp+'.1850.2014.psl.MA.'+variableD+'.NH.150.100.50'
#expname='IPSL-CM6A-LR.'+exp+'.1850.2014.psl.MA.'+'tas'+'.NH.150.100.50'
#expname='IPSL-CM6A-LR.'+exp+'.1850.2014.psl.MA.'+variableD+'.MA.150.100.50'
#expname='IPSL-CM6A-LR.'+exp+'.1850.2014.psl.MA.'+variableD+'.HMA.150.100.50'

sourceData='/data/mmenegoz/Analog/'
if exp in ['historical']:
    sourceOriginal=sourceData+'CMIP/'
elif exp in ['hist-GHG', 'hist-aer', 'hist-nat']:
    sourceOriginal=sourceData+'DAMIP/'+exp+'/'
else:
    sourceOriginal=sourceData+'ScenarioMIP/'+exp+'/'

sourceDataAn=sourceData+expname+'/ncAnalogs/'
resultsDir=sourceDataAn


info=expname.split('.')
model=info[0]
#exp=info[1]
iyrpiC=info[2]
fyrpiC=info[3]
piC=str(int(fyrpiC)-int(iyrpiC)+1)
variableX=info[4]
domainX=info[5]
variableY=info[6]
domainY=info[7]
Na=str(info[8])
Ns=str(info[9])
Nr=str(info[10])

iyr=2015 #iyr=1963
fyr=2100
#iyr=1850 #iyr=1963
#fyr=2014

outputVar='residtot'
inputVar='dyntot'
##

#if variableD in ['psl']:
#    domain=domainX
#else:
#    domain=domainY

# Teh script have been used for psl
domain=domainY

######
#fileNameD=variableD+'.anom.dyntot'+'_'+model+'_'+exp+'_'+memberD+'_'+domain+'_'+str(iyr)+'01_'+str(fyr)+'12_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_piC'+piC+'.nc'
# ScenarioMIP
fileNameD=variableD+'.anom.dyntot'+'_'+model+'_'+exp+'_'+memberD+'_'+domain+'_'+str(iyr)+'01_'+str(fyr)+'12_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_piC165.nc'

anomsD= xr.open_dataset(sourceDataAn+fileNameD)[variableD]
latD,lonD=climb.latlon(anomsD)
ylatD=anomsD.coords[latD]
xlonD=anomsD.coords[lonD]
units=anomsD.units
##To substract from original field--------------
##sys
if variableD=='snc':
    fileNameO=variableD+'_LImon_IPSL-CM6A-LR_'+exp+'_'+memberD+'_gr_185001-201412_shifted.nc'
else:
    #fileNameO=variableD+'_Amon_IPSL-CM6A-LR_'+exp+'_'+memberD+'_gr_185001-201412_shifted.nc'
    #fileNameO=variableD+'_Amon_IPSL-CM6A-LR_'+exp+'_'+memberD+'_gr_185001-202012_shifted.nc'
    fileNameO=variableD+'_Amon_IPSL-CM6A-LR_'+exp+'_'+memberD+'_gr_201501-210012_shifted.nc'

variableO=variableD
dsO= xr.open_dataset(sourceOriginal+fileNameO)[variableO]
latO,lonO=climb.latlon(dsO)
ylatO=dsO.coords[latO]
xlonO=dsO.coords[lonO]
unitO=dsO.units
if variableO=='pr':
    #dsO=3600*24*dsO
    #unitO='mm/day'
    unitO='mm/s'
elif variableO=='psl':
    dsO=dsO/100
    unitO='hPa'

fieldO=dom.field_dom(dsO.sel(time=slice(str(iyr)+"-"+str(1), str(fyr)+"-"+str(12))),domain)

#Residual values-----------------------------------

#Each member total total (historical) ----
climO = fieldO.groupby("time.month").mean("time")
anomsO= fieldO.groupby("time.month") - climO

#Internal component at each time step (monthly)-------------------------------
anomsR=anomsO.values-anomsD.values # 

#Saving monthly anomalies of residual field
daX= xr.DataArray(data=anomsR, dims=['time',latD,lonD],
              coords=[anomsD.time,anomsD.coords[latD].values,anomsD.coords[lonD].values])

daX.name= variableD
daX.attrs['long_name'] = variableD + 'total residual'
daX.attrs['units'] = unitO
ofileX=variableD+ '.anom.'+outputVar+fileNameD.split(inputVar)[1]
new_filename_x = resultsDir+ofileX
print ('saving to ', new_filename_x)
daX.to_netcdf(path=new_filename_x)
daX.close()
print ('finished saving')


