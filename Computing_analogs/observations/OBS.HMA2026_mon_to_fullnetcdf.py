import sys
sys.path.insert(1, '/home/msantola/MyPythonLibrary/ClimAnag/libhma/')
import climbasis as climb
import domain as dom
import dynad as dyn
from climbasis import *
import random
import os
import glob 

decomp='dyntot'
#decomp='dynint'
member='obs'
imon=1
fmon=12

#expname='obs.1950.2014.slp.noaaV2c_20.MA.t2m.cru_05.MA.50.25.100.met.deg0X2Y.std0X0Y.int1'
#expname='obs.1950.2014.slp.noaaV2c_20.MA.t2m.era5_10.MA.50.25.100.met.deg0X2Y.std0X0Y.int1'
#expname='obs.1950.2014.slp.noaaV2c_20.MA.t2m.berkeley_10.MA.50.25.100.met.deg0X2Y.std0X0Y.int1'
#expname='obs.1950.2014.slp.hadslp2_50.MA.t2m.cru_05.MA.50.25.100.met.deg0X2Y.std0X0Y.int1'
#expname='obs.1950.2014.slp.noaaV2c_20.MA.t2m.nclimgrid-ghcn_05.MA.50.25.100.met.deg0X2Y.std0X0Y.int1'
#expname='obs.1950.2014.slp.noaaV2c_20.MA.t2m.cru_05.NH.50.25.100.met.deg0X2Y.std0X0Y.int1'
#expname='obs.1950.2014.slp.hadslp2_50.MA.t2m.cru_05.NH.50.25.100.met.deg0X2Y.std0X0Y.int1'
#expname='obs.1950.2014.slp.era5_10.MA.t2m.cru_05.NH.50.25.100.met.deg0X2Y.std0X0Y.int1'
expname=sys.argv[1]
#expname='obs.1950.2014.slp.noaaV2c_20.MA.t2m.berkeley_10.MA.50.25.100.met.deg0X2Y.std0X0Y.int1'
#obs.1950.2014.slp.noaaV2c_20.MA.t2m.cru_05.MA.50.25.100.met.deg0X2Y.std0X0Y.int1:

#obs.1950.2014.slp.noaaV2c_20.MA.t2m.era5_10.MA.50.25.100.met.deg0X2Y.std0X0Y.int1:
#obs.1950.2014.slp.noaaV2c_20.MA.t2m.nclimgrid-ghcn_05.MA.50.25.100.met.deg0X2Y.std0X0Y.int1:

#expname='obs.1901.2014.slp.noaaV2c_20.MA.t2m.cru_05.MA.80.50.100.met.deg0X2Y.std0X0Y.int1_verification'
#expname='obs.1901.2014.slp.noaaV2c_20.MA.t2m.cru_05.NH.80.50.100.met.deg0X2Y.std0X0Y.int1_verification'

info=expname.split('.')
print(info)
sim='obs'
iyr=int(info[1])
fyr=int(info[2])

variableX=info[3]
#dataX=info[4]
dataX=info[4].split('_')[0]
domainXAn=info[5]
domainX=domainXAn

variableY=info[6]
#dataY=info[7]
dataY=info[7].split('_')[0]
domainY=info[8]

#domainX=domainY

Na=str(info[9])
Ns=str(info[10])
Nr=str(info[11])

met=expname.split('.met.')[1].split('.int')[0]
extra=expname.split('.met.')[1]#+'.'+expname.split('_')[3]
print(dataX+'_'+sim+'_'+domainX+'_'+str(iyr)+'_'+str(fyr)+'_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_'+variableX+'.'+dataX+'.'+domainXAn)
#
##
##
#sourceDataAn='/data/msantola/ClimAnag/obs.1960.2014.slp.noaaV2c_20.MA.t2m.era5_10.NH.40.20.100.met.deg0X2Y.std0X0Y.int1/ncAnalogs/'
sourceData='/data/msantola/ClimAnag/'
sourceDataAn=sourceData+expname+'/ncAnalogs/'

#parent_dir='/data/msantola/ClimAnag/'+expname
#directory='ncAnalogs/'

#path=os.path.join(parent_dir,directory)
#try:
#    os.mkdir(path)
#except OSError as error:
#    print(error)

resultsDir=sourceDataAn

#--------------------------------------------
calendar_mon_analogsX=[]

calendar_mon_analogsX=glob.glob(sourceDataAn+variableX+'.anom.'+decomp+'_mon*_'+dataX+'_'+sim+'_'+domainX+'_'+str(iyr)+'_'+str(fyr)+'_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_'+variableX+'.'+dataX+'.'+domainXAn+'.nc')

#calendar_mon_analogsX=glob.glob(sourceDataAn+'slp.anom.dyntot_mon*_noaaV2c_obs_NH_1960_2014_Na40_Ns20_Nr100_slp.noaaV2c.MA.nc')

calendar_mon_analogsX=sorted(calendar_mon_analogsX,key=str.lower)
print(calendar_mon_analogsX)

calendar_anomsX=[]
for fileName in calendar_mon_analogsX:
    fX=xr.open_dataset(fileName)[variableX]
    calendar_anomsX.append(fX)
print(calendar_anomsX)

calendar_mon_analogsY=[]
calendar_mon_analogsY=glob.glob(sourceDataAn+variableY+'.anom.'+decomp+'_mon*_'+dataY+'_'+sim+'_'+domainY+'_'+str(iyr)+'_'+str(fyr)+'_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_'+variableX+'.'+dataX+'.'+domainXAn+'.nc')
#calendar_mon_analogsY=glob.glob(sourceDataAn+'t2m.anom.dyntot_mon*_cru_obs_NH_1901_2014_Na80_Ns50_Nr100_slp.noaaV2c.MA.nc')
#calendar_mon_analogsY=glob.glob(sourceDataAn+'t2m.anom.dyntot_mon*_nclimgrid-ghcn_obs_NH_1948_2014_Na80_Ns50_Nr100_slp.noaaV2c.MA.nc')
#calendar_mon_analogsY=glob.glob(sourceDataAn+'t2m.anom.dyntot_mon*_era5_obs_NH_1960_2014_Na40_Ns20_Nr100_slp.noaaV2c.MA.nc')

calendar_mon_analogsY=sorted(calendar_mon_analogsY,key=str.lower)
print(calendar_mon_analogsY)

calendar_anomsY=[]
for fileName in calendar_mon_analogsY:
    fY=xr.open_dataset(fileName)[variableY]
    calendar_anomsY.append(fY)
###
##Reordering
##
nyr=fyr-iyr+1
time_ar=pd.date_range(start=str(iyr)+'-01-01',end=str(fyr+1)+'-01-01',freq='M')

latX,lonX=climb.latlon(calendar_anomsX[0])
latY,lonY=climb.latlon(calendar_anomsY[0])

monthly_anomsX=[]
monthly_anomsY=[]
for year in np.arange(0,nyr,1):
    for mon in np.arange(0,12,1):
        tmpX=calendar_anomsX[mon][year]
        tmpY=calendar_anomsY[mon][year]
        monthly_anomsX.append(tmpX)
        monthly_anomsY.append(tmpY)

monthly_anomsX_ar=np.array(monthly_anomsX)
monthly_anomsY_ar=np.array(monthly_anomsY)

###
##Variable X
ofileNameX=variableX+'.anom.'+decomp+'_'+dataX+'_'+sim+'_'+domainX+'_'+str(iyr)+'01_'+str(fyr)+'12_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_'+variableX+'.'+dataX+'.'+domainXAn+'_'+extra+'.nc'
print(ofileNameX)

dsX= xr.DataArray(data=monthly_anomsX_ar,dims=["time",latX,lonX],
                  coords=[time_ar,calendar_anomsX[0].coords[latX].values,calendar_anomsX[0].coords[lonX].values])
dsX.name= variableX
dsX.attrs['long_name'] = variableX + decomp + expname
dsX.attrs['units'] = calendar_anomsX[0].units
new_filenameX = resultsDir+ofileNameX
dsX.to_netcdf(path=new_filenameX)
dsX.close()
print ('finished saving')


###
##Variable Y
###
ofileNameY=variableY+'.anom.'+decomp+'_'+dataY+'_'+sim+'_'+domainY+'_'+str(iyr)+'01_'+str(fyr)+'12_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_'+variableX+'.'+dataX+'.'+domainXAn+'_'+extra+'.nc'

dsY= xr.DataArray(data=monthly_anomsY_ar,dims=["time",latY,lonY],
                  coords=[time_ar,calendar_anomsY[0].coords[latY].values,calendar_anomsY[0].coords[lonY].values])
dsY.name= variableY
dsY.attrs['long_name'] = variableY + decomp + expname
dsY.attrs['units'] = calendar_anomsY[0].units
new_filenameY = resultsDir+ofileNameY
dsY.to_netcdf(path=new_filenameY)
dsY.close()
print ('finished saving')

