import sys
sys.path.insert(1, '/home/msantola/MyPythonLibrary/ClimAnag/libhma/')
import climbasis as climb
import domain as dom
import dynad as dyn
from climbasis import *

##Loading field of anomalies from dynamical adjustement---------------
expname=str(sys.argv[1])
#expname='obs.1979.2020.slp.era5.SibH.t1000.era5.global.40.20.100.met.deg0.std.int1'
sourceDataO='/data/msantola/obs/'
sourceData='/data/msantola/ClimAnag/'

sourceDataAn=sourceData+expname+'/ncAnalogs/'
resultsDir=sourceDataAn

info=expname.split('.')

print(info)
sim=info[0]
iyr=int(info[1])
fyr=int(info[2])

variableX=info[3]
dataX=info[4].split('_')[0]
domainXAn=info[5]
#domainX=domainXAn

variableY=info[6]
dataY=info[7].split('_')[0]
domainY=info[8]

domainX=domainY

Na=str(info[9])
Ns=str(info[10])
Nr=str(info[11])


met=expname.split('.met.')[1].split('.int')[0]
extra=expname.split('.met.')[1]#+'.'+expname.split('_')[3]

#infoY=obs.get_obs(variableY,dataY)

outputVar='residtot'
inputVar='dyntot'

###
##Opening X (slp) dynamical field
variableXD=variableX
domainXD=domainX
dataXD=dataX
print(variableXD,domainXD,dataXD)

fileNameXD=variableX+'.anom.dyntot_'+dataX+'_'+sim+'_'+domainX+'_'+str(iyr)+'01_'+str(fyr)+'12_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_'+variableX+'.'+dataX+'.'+domainXAn+'_'+extra+'.nc'
anomsXD= xr.open_dataset(sourceDataAn+fileNameXD)[variableX]
latXD,lonXD=climb.latlon(anomsXD)
ylatXD=anomsXD.coords[latXD]
xlonXD=anomsXD.coords[lonXD]
unitsXD=anomsXD.units

##Opening X (slp) original field
fileNameXO='slp.mon.era5_194001-202311_1.0x1.0.nc'
dsXO = xr.open_dataset(sourceDataO+dataX+'/'+fileNameXO)['msl'][:,0,:,:]
dsXO=dsXO/100 
unitsXO= 'hPa'
#unitsX=dsX.units
dsXO=dom.shifting_grid(dsXO)
fieldXO=dom.field_dom(dsXO,domainX)
latXO,lonXO=climb.latlon(fieldXO)
ylatXO=fieldXO.coords[latXO]
xlonXO=fieldXO.coords[lonXO]

#Opening Y (temperature) dynamical field
variableYD=variableY
domainYD=domainY
dataYD=dataY
print(variableYD,domainYD,dataYD)

fileNameYD=variableY+'.anom.dyntot_'+dataY+'_'+sim+'_'+domainY+'_'+str(iyr)+'01_'+str(fyr)+'12_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_'+variableX+'.'+dataX+'.'+domainXAn+'_'+extra+'.nc'
anomsYD= xr.open_dataset(sourceDataAn+fileNameYD)[variableYD]
latYD,lonYD=climb.latlon(anomsYD)
ylatYD=anomsYD.coords[latYD]
xlonYD=anomsYD.coords[lonYD]
unitsYD=anomsYD.units



#Opening Y (temperature) original field

fileNameYO='cru_ts4_mon_1901.2020.tmp.dat.nc'
dsYO= xr.open_dataset(sourceDataO+dataY+'/'+fileNameYO)['tmp']
dsYO=dom.reversing_lat(dsYO)
unitsYO='C'
fieldYO=dom.field_dom(dsYO,domainY)
latYO,lonYO=climb.latlon(fieldYO)
ylatYO=fieldYO.coords[latYO]
xlonYO=fieldYO.coords[lonYO]


deg=0
calendarAnoms_XO=[]
calendarAnoms_YO=[]
for rmon in np.arange(1,13,1):
    tmpXd=climb.target_det(fieldXO,rmon,iyr,fyr,iyr,fyr,deg)
    tmpYd=climb.target_det(fieldYO,rmon,iyr,fyr,iyr,fyr,deg)
    calendarAnoms_XO.append(tmpXd)
    calendarAnoms_YO.append(tmpYd)

##Reordering
nyr=int(fyr)-int(iyr)+1
#time_ar=pd.date_range(start=str(iyrAn)+'-01',end=str(fyrAn+1)+'-01',freq='M')

monthly_anomsXO=[]
monthly_anomsYO=[]
for year in np.arange(0,nyr,1):
    for mon in np.arange(0,12,1):
        #print(mon,year)
        tmpX=calendarAnoms_XO[mon][year]
        tmpY=calendarAnoms_YO[mon][year]
        #print(tmp.time)
        monthly_anomsXO.append(tmpX)
        monthly_anomsYO.append(tmpY)


#fieldXO=dsXO.sel(time=slice(str(iyr)+"-"+str(1), str(fyr)+"-"+str(12)))
#climXO = fieldXO.groupby('time.month').mean('time')
#anomsXO = fieldXO.groupby('time.month') - climXO
#anomsXR=anomsXO.values-anomsXD.values
#print('O',anomsXO[0,0,0].values,'D',anomsXD[0,0,0].values,'R',anomsXR[0,0,0])

anomsXO=np.array(monthly_anomsXO)
anomsXR=anomsXO-anomsXD.values 

#fieldYO=dsYO.sel(time=slice(str(iyr)+"-"+str(1), str(fyr)+"-"+str(12)))
#climYO = fieldYO.groupby('time.month').mean('time')
#anomsYO = fieldYO.groupby('time.month') - climYO
#anomsYR=anomsYO.values-anomsYD.values
#print('O',anomsYO[0,0,0].values,'D',anomsYD[0,0,0].values,'R',anomsYR[0,0,0])

anomsYO=np.array(monthly_anomsYO)
anomsYR=anomsYO-anomsYD.values

print('O',anomsXO[0,0,0],'D',anomsXD[0,0,0],'R',anomsXR[0,0,0])
print('O',anomsYO[0,0,0],'D',anomsYD[0,0,0],'R',anomsYR[0,0,0])

#Saving monthly anomalies of residual field
daXR= xr.DataArray(data=anomsXR, dims=['time',latXD,lonXD],coords=[anomsXD.time,anomsXD.coords[latXD].values,anomsXD.coords[lonXD].values])
daXR.name= variableXD
daXR.attrs['long_name'] = variableXD + 'total residual' + '_expname:'+expname
daXR.attrs['units'] = unitsXD
ofileXR=variableXD+ '.anom.'+outputVar+fileNameXD.split(inputVar)[1]
new_filename_XR = resultsDir+ofileXR
#print ('saving to ', new_filename_XR)
daXR.to_netcdf(path=new_filename_XR)
daXR.close()
#print ('finished saving')

#Saving monthly anomalies of residual field
daYR= xr.DataArray(data=anomsYR, dims=['time',latYD,lonYD],coords=[anomsYD.time,anomsYD.coords[latYD].values,anomsYD.coords[lonYD].values])
daYR.name= variableYD
daYR.attrs['long_name'] = variableYD + 'total residual' + '_expname:'+expname
daYR.attrs['units'] = unitsYD
ofileYR=variableYD+ '.anom.'+outputVar+fileNameYD.split(inputVar)[1]
new_filename_YR = resultsDir+ofileYR
#print ('saving to ', new_filename_YR)
daYR.to_netcdf(path=new_filename_YR)
daYR.close()
print ('saving to',resultsDir)
print(expname)
print(ofileXR)
print(ofileYR)





