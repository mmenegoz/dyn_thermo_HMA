'''
nohup bash -c ' for i in 1  2 3 4 5 6 7 8 9 10 11 12;do
echo "$i"
python3 OBS.HMA2024_dynadj_slp.era5.tas.CRU.py ${i}
done
'
> output.log &
'''

import sys
#sys.path.insert(1, '/home/msantolaria/Documents/MyPythonLibrary/ClimAnag/')
sys.path.insert(1, '/home/msantola/MyPythonLibrary/ClimAnag/libhma/')
import climbasis as climb
import domain as dom
import dynad as dyn
from climbasis import *
import os


# Parameters-----------------------------------
domainXAn='MA'#str(sys.argv[1])#'SibH'
domainX='MA'
domainY='MA'

Na=50
Ns=25
Nr=100


degX=0
degY=2#'glob'
method='deg'+str(degX)+'X'+str(degY)+'Y'+'.'+'std'+'0X0Y'
#methodY='deg'+str(deg)+'.'+'std'+'XY'
iyr=1950
fyr=2014
print(fyr-iyr+1)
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
dataY='cru'
resY='05'

variableX='slp'
dataX='era5'
resX='10'

outputVarName='dyntot'
expname=model+'.'+periodAn+'.'+variableX+'.'+dataX+'_'+resX+'.'+domainXAn+'.'+variableY+'.'+dataY+'_'+resY+'.'+domainY+'.'+str(Na)+'.'+str(Ns)+'.'+str(Nr)+'.met.'+method+'.int'+str(interval)
print(expname)

sourceDir='/data/msantola/obs/'
#sourceDir='/home/msantolaria/Documents/Data/'

##
#fileNameX='slp.mon.era5_194001-202311_r360x180.nc'
fileNameX='slp.mon.era5_194001-202311_1.0x1.0.nc'
sourceDataX=sourceDir+dataX+'/'
dsX = xr.open_dataset(sourceDataX+fileNameX)['msl'][:,0,:,:]
dsX=dsX/100 
unitsX= 'hPa'
#unitsX=dsX.units
dsX=dom.shifting_grid(dsX)
dsX=dom.reversing_lat(dsX)
fieldX=dom.field_dom(dsX,domainX)
latX,lonX=climb.latlon(fieldX)
ylatX=fieldX.coords[latX]
xlonX=fieldX.coords[lonX]
##

#Output Dir----------------------------------------------------------------
#parent_dir='/home/msantolaria/Documents/MyResearch/ClimAnag/OBS/'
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

sourceDataY=sourceDir+dataY+'/'
fileNameY='cru_ts4_mon_1901.2020.tmp.dat.nc'
dsY= xr.open_dataset(sourceDataY+'/'+fileNameY)['tmp']
dsY=dom.reversing_lat(dsY)
unitsY='C'
fieldY=dom.field_dom(dsY,domainY)
latY,lonY=climb.latlon(fieldY)
ylatY=fieldY.coords[latY]
xlonY=fieldY.coords[lonY]

###
##TAS global mean removed
###ts_anoms_tas.cru_global_JFMAMJJASOND_1950-2014.txt
#fitFile='ts_vals_tas.CRU_global_JFMAMJJASOND_'+str(iyr)+'-'+str(fyr)+'.txt'
#fitFile='ts_anoms_tas.CRU_global_annual_1950-2020.txt'
#tas_global=np.loadtxt('/home/msantolaria/Documents/MyResearch/ClimAnag/Results/'+fitFile)
###
##Forced signal
###
#dsXEM=xr.open_dataset('/home/msantolaria/Documents/Data/IPSLAang/'+'psl-historical_IPSL_185001_201412_shifted_noaaV2c.nc')['psl']
#dsXEM=dsXEM/100

#dsXEM_period=dsXEM.(time=slice(str(iyr)+"-"+str(imon), str(fyr)+"-"+str(fmon)))
#dsX_period=dsX.sel(time=slice(str(iyr)+"-"+str(imon), str(fyr)+"-"+str(fmon)))

#dsXint=dsX_period.values-dsXEM_period.values
#dsXint_xr= xr.DataArray(data=dsXint, dims=["time",latX,lonX],coords=[dsX_period.time,dsX.coords[latX],dsX.coords[lonX]])

#fieldXint=dsXint_xr
####
#dsYEM=xr.open_dataset('/home/msantolaria/Documents/Data/IPSLAang/'+'tas-historical_IPSL_185001_201412_shifted_r720x360_CRU.nc')['tas']
#dsYEM=dsYEM-273.15
#dsYEM_period=dsYEM.sel(time=slice(str(iyr)+"-"+str(imon), str(fyr)+"-"+str(fmon)))
#dsY_period=dsY.sel(time=slice(str(iyr)+"-"+str(imon), str(fyr)+"-"+str(fmon)))

#dsYint=dsY_period.values-dsYEM_period.values
#dsYint_xr= xr.DataArray(data=dsYint, dims=["time",latY,lonY],coords=[dsY_period.time,dsY.coords[latY],dsY.coords[lonY]])

#fieldYint=dsYint_xr

### Monthly selection for historical fields----------------
#-------------
##Total 
valsX,anomsX=climb.monthly_selection(fieldX,rmon,iyr,fyr)
valsY,anomsY=climb.monthly_selection(fieldY,rmon,iyr,fyr)
##-----------
##Internal - EM removed
#valsX,anomsX=climb.monthly_selection(fieldXint,rmon,iyr,fyr)
#valsY,anomsY=climb.monthly_selection(fieldYint,rmon,iyr,fyr)

##Removing annual global trend
#tas_global_xr= xr.DataArray(data=tas_global, dims=["time"],coords=[anomsY.time])
#Global TAS mean removed
#par_global_HMA=climb.trend_vect(tas_global_xr,anomsY,'time')
#anoms_detrend_Y=anomsY-par_global_HMA[0]*tas_global_xr+par_global_HMA[1]

#anoms_detrend_X=climb.detrend_dim(anomsX, 'time', deg=deg)
anoms_detrend_Y=climb.detrend_dim(anomsY, 'time', deg=degY)

monthlyValuesX=anomsX
monthlyValuesY=anoms_detrend_Y
monthlyValuesXAn=anomsX

###
##Computing analogs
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

