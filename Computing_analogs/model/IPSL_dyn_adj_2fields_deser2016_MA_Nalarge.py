'''
for line in $(cat member5.txt); do
for i in 1 2 3 4 5 6 7 8 9 10 11 12;do
echo "$i"
python3 IPSL-DESER.py ${line} ${i} ${exp}
done
done
'''

import sys
sys.path.insert(1, '/home/mmenegoz/travaux_martin/Analog/dyn_thermo_HMA/Computing_analogs/model/libhma/')
import climbasis as climb
from climbasis import *
import domain as dom
from domain import *
import dynad as dyn
from dynad import *
import os



# Parameters
#iyrAmon=2015 ## 1850
#fyrAmon=2100   ## 2014
iyrAmon=1850 ## 1850
fyrAmon=2014   ## 2014
#iyrAmon=1963 ## 1850
#fyrAmon=2014   ## 2014
iyrpiC=1850 ## 1850
fyrpiC=2014   ## 2014

nyr=fyrpiC-iyrpiC+1
print(nyr)
imon=1
fmon=12
domainX='MA'
variableX='psl'
#domainY='HMA'
domainY='MA'
#domainY='NH'
variableY=(sys.argv[4])
mip=(sys.argv[5])
outputVarName='dyntot'
member=str(sys.argv[1])
#member='r1i1p1f1'
#rmon=1
rmon=int(sys.argv[2])
exp=str(sys.argv[3])
months=['01','02','03','04','05','06','07','08','09','10','11','12']
monthName='mon'+months[rmon-1]

sourceData='/data/mmenegoz/Analog/CONTROL/'
if mip == 'CMIP':
    sourceData_exp='/data/mmenegoz/Analog/'+mip+'/'
else:
    sourceData_exp='/data/mmenegoz/Analog/'+mip+'/'+exp+'/'

Na=150 ## 150 Deser et al. 2017
Ns=100  ## 100 Deser et al. 2017
Nr=50 ## 50 Deser et al. 2017
piC=nyr
model='IPSL-CM6A-LR'
expname=model+'.'+exp+'.'+str(iyrAmon)+'.'+str(fyrAmon)+'.'+variableX+'.'+domainX+'.'+variableY+'.'+domainY+'.'+str(Na)+'.'+str(Ns)+'.'+str(Nr)
print(expname)
#Ouput Dir----------------------------------------------------------------
parent_dir='/data/mmenegoz/Analog/'
directory=expname

if mip == 'DAMIP':
    file_date='185001-202012'
elif mip == 'CMIP':
    file_date='185001-201412'
elif mip == 'ScenarioMIP':
    file_date='201501-210012'

path=os.path.join(parent_dir,directory)
try:
    os.mkdir(path)
except OSError as error:
    print(error)

directoryAn='MonAnalogs/'
pathAn=os.path.join(path,directoryAn)

try:
    os.mkdir(pathAn)
except OSError as error:
    print(error)

resultsDir=pathAn
#PiControl----------------------------------------------------------------------
fileNameXpiC='psl_Amon_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-201412_shifted.nc'
variableXpiC=fileNameXpiC.split('_')[0]
dataXpiC=fileNameXpiC.split('_')[2]
expXpiC=fileNameXpiC.split('_')[3]
memberXpiC=fileNameXpiC.split('_')[4]

dsXpiC= xr.open_dataset(sourceData+fileNameXpiC)[variableXpiC]
latXpiC,lonXpiC=climb.latlon(dsXpiC)
ylatXpiC=dsXpiC.coords[latXpiC]
xlonXpiC=dsXpiC.coords[lonXpiC]
dsXpiC=dsXpiC/100
unitXpiC='hPa'

fieldXpiC=dom.field_dom(dsXpiC,domainX)


##historical SLP----------------------------
###sys
fileNameX='psl_Amon_IPSL-CM6A-LR_'+exp+'_'+member+'_gr_'+file_date+'_shifted.nc'

# Opening file
variableX=fileNameX.split('_')[0]
dataX=fileNameX.split('_')[2]
expX=fileNameX.split('_')[3]
memberX=fileNameX.split('_')[4]

dsX= xr.open_dataset(sourceData_exp+fileNameX)[variableX]
latX,lonX=climb.latlon(dsX)
ylatX=dsX.coords[latX]
xlonX=dsX.coords[lonX]
dsX=dsX/100
unitX='hPa'

fieldX=dom.field_dom(dsX,domainX)
# Name of the prefix depending on the variable
if variableY == 'tas' or variableY == 'pr' or variableY == 'zg' or variableY == 'ua' or variableY == 'va' or variableY == 'uas' or variableY == 'vas' or variableY in 'psl':
    pref='Amon'
elif variableY == 'snc':
    pref='LImon'
#Y PiControl----------------------------------------------------------------------
fileNameYpiC=variableY+'_'+pref+'_IPSL-CM6A-LR_piControl_r1i1p1f1_gr_185001-201412_shifted.nc'
variableYpiC=fileNameYpiC.split('_')[0]
dataYpiC=fileNameYpiC.split('_')[2]
expYpiC=fileNameYpiC.split('_')[3]
memberYpiC=fileNameYpiC.split('_')[4]

dsYpiC= xr.open_dataset(sourceData+fileNameYpiC)[variableYpiC]
latYpiC,lonYpiC=climb.latlon(dsYpiC)
ylatYpiC=dsYpiC.coords[latYpiC]
xlonYpiC=dsYpiC.coords[lonYpiC]

fieldYpiC=dom.field_dom(dsYpiC,domainY)

# Y historical ---------------------------
fileNameY=variableY+'_'+pref+'_IPSL-CM6A-LR_'+exp+'_'+member+'_gr_'+file_date+'_shifted.nc'

#variableY=fileNameY.split('_')[0]
dataY=fileNameY.split('_')[2]
expY=fileNameY.split('_')[3]
memberY=fileNameY.split('_')[4]

dsY = xr.open_dataset(sourceData_exp+fileNameY)[variableY]
unitY=dsY.units
fieldY=dom.field_dom(dsY,domainY)

### Monthly selection for piCTRL fields---------------------------------------------------
#valsXpiC,anomsXpiC=climb.monthly_selection(fieldXpiC,rmon,iyr,fyr)
#valsYpiC,anomsYpiC=climb.monthly_selection(fieldYpiC,rmon,iyr,fyr)

month_idxs_XpiC=fieldXpiC.groupby('time.month').groups
month_idxs_YpiC=fieldYpiC.groupby('time.month').groups
# Extract the time indices corresponding to all the Januarys
selmon_idxs_XpiC=month_idxs_XpiC[rmon]
selmon_idxs_YpiC=month_idxs_YpiC[rmon]
# Extract the january months by selecting
valsXpiC=fieldXpiC.isel(time=selmon_idxs_XpiC) #All Januries from 1850-2014 piControl
valsYpiC=fieldYpiC.isel(time=selmon_idxs_YpiC)


#Extract the same but for shorter period to compute anomalies--------------------------------
if mip == 'ScenarioMIP': # ScnearioMIP available over other dates than PiC
    fieldXpiC_period=fieldXpiC.sel(time=slice(str(iyrpiC)+"-"+str(1), str(fyrpiC)+"-"+str(12)))
    fieldYpiC_period=fieldYpiC.sel(time=slice(str(iyrpiC)+"-"+str(1), str(fyrpiC)+"-"+str(12)))
else:
    fieldXpiC_period=fieldXpiC.sel(time=slice(str(iyrAmon)+"-"+str(1), str(fyrAmon)+"-"+str(12)))
    fieldYpiC_period=fieldYpiC.sel(time=slice(str(iyrAmon)+"-"+str(1), str(fyrAmon)+"-"+str(12)))

month_idxs_XpiC_period=fieldXpiC_period.groupby('time.month').groups
month_idxs_YpiC_period=fieldYpiC_period.groupby('time.month').groups
# Extract the time indices corresponding to all the Januarys
selmon_idxs_XpiC_period=month_idxs_XpiC_period[rmon]
selmon_idxs_YpiC_period=month_idxs_YpiC_period[rmon]
# Extract the january months by selecting
valsXpiC_period=fieldXpiC_period.isel(time=selmon_idxs_XpiC_period) #All Januries from 1850-2014 piControl
valsYpiC_period=fieldYpiC_period.isel(time=selmon_idxs_YpiC_period)
    
anomsXpiC=valsXpiC-valsXpiC_period.mean('time')
anomsYpiC=valsYpiC-valsYpiC_period.mean('time')

### Monthly selection for piCTRL fields----------------
valsX,anomsX=climb.monthly_selection(fieldX,rmon,iyrAmon,fyrAmon)
valsY,anomsY=climb.monthly_selection(fieldY,rmon,iyrAmon,fyrAmon)

Xh_year=[]
Yh_year=[]
for year in np.arange(iyrAmon,fyrAmon+1,1):
    Xh,Yh=dyn.climAnalogs_piC_2fields(anomsXpiC,anomsX,anomsYpiC,year,Na,Ns,Nr,iyrpiC,fyrpiC)
    Xh_year.append(Xh)
    Yh_year.append(Yh)


##We need to save 4 files, slp analogs, t analogs, pr analogs and snc analogs
daX= xr.DataArray(data=Xh_year, dims=["time",latX,lonX],
                  coords=[anomsX.time,anomsX.coords[latX],anomsX.coords[lonX]])
daX.name= variableX
daX.attrs['long_name'] = 'mon%i'%(rmon)
daX.attrs['units'] = 'hPa'
ofileX='%s.anom.%s_%s_%s_%s_%s_%s_%i_%i_Na%i_Ns%i_Nr%i_piC%i.nc'%(fileNameX.split('_')[0],outputVarName,monthName,fileNameX.split('_')[2],fileNameX.split('_')[3],fileNameX.split('_')[4],domainX,iyrAmon,fyrAmon,Na,Ns,Nr,nyr)
new_filename_x = resultsDir+ofileX
print ('saving to ', new_filename_x)
daX.to_netcdf(path=new_filename_x)
daX.close()
print ('finished saving')

daY= xr.DataArray(data=Yh_year,  dims=["time",latYpiC,lonYpiC],
                  coords=[anomsX.time,anomsYpiC.coords[latYpiC],anomsYpiC.coords[lonYpiC]])

daY.name= variableY
daY.attrs['long_name'] = 'mon%i'%(rmon)
daY.attrs['units'] = 'K'
ofileY='%s.anom.%s_%s_%s_%s_%s_%s_%i_%i_Na%i_Ns%i_Nr%i_piC%i.nc'%(fileNameY.split('_')[0],outputVarName,monthName,fileNameY.split('_')[2],fileNameY.split('_')[3],fileNameY.split('_')[4],domainY,iyrAmon,fyrAmon,Na,Ns,Nr,nyr)
new_filename_y = resultsDir+ofileY
print ('saving to ', new_filename_y)
daY.to_netcdf(path=new_filename_y)
daY.close()
print ('finished saving')

