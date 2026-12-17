'''
nohup bash -c 'for i in  1 2 3 4 5 6 7 8 9 10 11 12;do
echo "$i"
python3  OBS.HMA2026_dynadj_slp.noaaV2c.tas.berkeley.py ${i}
done' > berkeley.log 2>&1 &
'''

import sys
sys.path.insert(1, '/home/msantola/MyPythonLibrary/ClimAnag/libhma/')
import climbasis as climb
import domain as dom
import dynad as dyn
from climbasis import *
import os



# Parameters-----------------------------------
domainXAn='MA'#str(sys.argv[1])#
domainX='MA'
domainY='MA'

Na=80
Ns=50
Nr=100


degX=0
degY=2
method='deg'+str(degX)+'X'+str(degY)+'Y'+'.'+'std'+'0X0Y'

iyr=1901
fyr=2014
interval=1
periodAn=str(iyr)+'.'+str(fyr)

imon=1
fmon=12

#rmon=1
rmon=int(sys.argv[1])
months=['01','02','03','04','05','06','07','08','09','10','11','12']
monthName='mon'+months[rmon-1]


model='obs'
member='obs'

#levelY=1000
variableY='t2m'#+str(levelY)
dataY='berkeley'
resY='10'

variableX='slp'
dataX='noaaV2c'
resX='20'

outputVarName='dyntot'

expname=model+'.'+periodAn+'.'+variableX+'.'+dataX+'_'+resX+'.'+domainXAn+'.'+variableY+'.'+dataY+'_'+resY+'.'+domainY+'.'+str(Na)+'.'+str(Ns)+'.'+str(Nr)+'.met.'+method+'.int'+str(interval)
print(expname)

sourceDir='/data/msantola/obs/'

###
fileNameX='prmsl_only.mon.mean.noaaV2c_185101-201412_2.0x2.0.nc'
sourceDataX=sourceDir+dataX+'/'
dsX = xr.open_dataset(sourceDataX+fileNameX)['prmsl']
dsX=dsX/100 
unitsX= 'hPa'
dsX=dom.shifting_grid(dsX)
#dsX=dom.reversing_lat(dsX)
fieldX=dom.field_dom(dsX,domainX)
print(fieldX.shape)
latX,lonX=climb.latlon(fieldX)
ylatX=fieldX.coords[latX]
xlonX=fieldX.coords[lonX]
###

#Output Dir----------------------------------------------------------------
parent_dir='/data/msantola/ClimAnag/'
directory=expname
path=os.path.join(parent_dir,directory)
try:
    os.mkdir(path)
except OSError as error:
    print(error)

directoryNc='ncAnalogs/'
pathNc=os.path.join(path,directoryNc)
try:
    os.mkdir(pathNc)
except OSError as error:
    print(error)
resultsDir=pathNc

directoryPlots='Plots/'
pathAn=os.path.join(path,directoryPlots)
try:
    os.mkdir(pathAn)
except OSError as error:
    print(error)

directoryResults='Results/'
pathAn=os.path.join(path,directoryResults)
try:
    os.mkdir(pathAn)
except OSError as error:
    print(error)

#ASSOCIATED FIELD-------------------------------------

sourceDataY=sourceDir+'berkeley-earth'+'/'
fileNameY='Complete_TAVG_LatLong1.nc'
dsY_raw= xr.open_dataset(sourceDataY+'/'+fileNameY)['temperature']
n = dsY_raw.sizes["time"]

new_time = pd.date_range(
    start="1750-01-01",
    periods=n,
    freq="MS"   # Month Start
)
dsY = dsY_raw.assign_coords(time=new_time)
unitsY='C'
fieldY=dom.field_dom(dsY,domainY)
latY,lonY=climb.latlon(fieldY)
ylatY=fieldY.coords[latY]
xlonY=fieldY.coords[lonY]
print(fieldY.shape)

### Monthly selection for historical fields----------------
#-------------
##Total 
valsX,anomsX=climb.monthly_selection(fieldX,rmon,iyr,fyr)
valsY,anomsY=climb.monthly_selection(fieldY,rmon,iyr,fyr)
##-----------
##Removing annual global trend
##tas_global_xr= xr.DataArray(data=tas_global, dims=["time"],coords=[anomsY.time])
#Global TAS mean removed
##par_global_HMA=climb.trend_vect(tas_global_xr,anomsY,'time')
##anoms_detrend_Y=anomsY-par_global_HMA[0]*tas_global_xr+par_global_HMA[1]


anoms_detrend_Y=climb.detrend_dim(anomsY, 'time', deg=degY)

monthlyValuesX=anomsX
monthlyValuesY=anoms_detrend_Y
monthlyValuesXAn=anomsX

###
##Computing analogs per month-year
###

Xh_year=[]
Yh_year=[]
for year in np.arange(iyr,fyr+1,1):
    Xh,Yh=dyn.climAnalogs_2fields_ref(monthlyValuesX,monthlyValuesY,monthlyValuesXAn,
                                domainXAn,year,Na,Ns,Nr,
                                      iyr,fyr,interval,uncertainty=False)

    Xh_year.append(Xh)
    Yh_year.append(Yh)

##Saving---
daX= xr.DataArray(data=Xh_year, dims=["time",latX,lonX],
                  coords=[anomsX.time,anomsX.coords[latX],anomsX.coords[lonX]])
daX.name= variableX
daX.attrs['long_name'] = 'mon%i- exp %s'%(rmon, expname)
daX.attrs['units'] = unitsX
ofileX='%s.anom.%s_%s_%s_%s_%s_%i_%i_Na%i_Ns%i_Nr%i_%s.%s.%s.nc'%(variableX,outputVarName,monthName,dataX,member,domainX,iyr,fyr,Na,Ns,Nr,variableX,dataX,domainXAn)
new_filename_x = resultsDir+ofileX
print ('saving to ', new_filename_x)
daX.to_netcdf(path=new_filename_x)
daX.close()
print ('finished saving')


daY= xr.DataArray(data=Yh_year, dims=["time",latY,lonY],
                  coords=[anomsY.time,anomsY.coords[latY],anomsY.coords[lonY]])
daY.name= variableY
daY.attrs['long_name'] = 'mon%i- exp %s'%(rmon, expname)
daY.attrs['units'] = unitsY
ofileY='%s.anom.%s_%s_%s_%s_%s_%i_%i_Na%i_Ns%i_Nr%i_%s.%s.%s.nc'%(variableY,outputVarName,monthName,dataY,member,domainY,iyr,fyr,Na,Ns,Nr,variableX,dataX,domainXAn)

new_filename_y = resultsDir+ofileY
print ('saving to ', new_filename_y)
daY.to_netcdf(path=new_filename_y)
daY.close()
print ('finished saving')

print(expname)

