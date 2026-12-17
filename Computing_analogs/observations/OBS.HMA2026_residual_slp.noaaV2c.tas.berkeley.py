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

deg=2
info=expname.split('.')

print(info)
sim=info[0]
iyr=int(info[1])
fyr=int(info[2])

variableX=info[3]
dataX=info[4].split('_')[0]
resX=info[4].split('_')[1]

domainXAn=info[5]
#domainX=domainXAn

variableY=info[6]
dataY=info[7].split('_')[0]
resY=info[7].split('_')[1]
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

fileNameXO='prmsl_only.mon.mean.noaaV2c_185101-201412_2.0x2.0.nc'#infoO.get('filename')
dsXO = xr.open_dataset(sourceDataO+dataX+'/'+fileNameXO)['prmsl']
dsXO=dsXO/100
unitsXO= 'hPa'
print(dsXO.shape)
dsXO=dom.shifting_grid(dsXO)
#dsXO=dom.reversing_lat(dsXO)
#fieldXO=dsXO
fieldXO=dom.field_dom(dsXO,domainX)
print(fieldXO.shape)
latXO,lonXO=climb.latlon(dsXO)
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

fileNameYO='Complete_TAVG_LatLong1.nc'
dsYO_raw= xr.open_dataset(sourceDataO+'berkeley-earth/'+fileNameYO)['temperature']
n = dsYO_raw.sizes["time"]

new_time = pd.date_range(
    start="1750-01-01",
    periods=n,
    freq="MS"   # Month Start
)
dsYO = dsYO_raw.assign_coords(time=new_time)
unitsYO='C'
fieldYO=dom.field_dom(dsYO,domainY)
latYO,lonYO=climb.latlon(fieldYO)
ylatYO=fieldYO.coords[latYO]
xlonYO=fieldYO.coords[lonYO]
print(fieldYO.shape)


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

anomsXO=np.array(monthly_anomsXO)
anomsXR=anomsXO-anomsXD.values 

anomsYO=np.array(monthly_anomsYO)
anomsYR=anomsYO-anomsYD.values

#Saving monthly anomalies of residual field
daXR= xr.DataArray(data=anomsXR, dims=['time',latXD,lonXD],coords=[anomsXD.time,anomsXD.coords[latXD].values,anomsXD.coords[lonXD].values])
daXR.name= variableXD
daXR.attrs['long_name'] = variableXD + 'total residual' + '_expname:'+expname
daXR.attrs['units'] = unitsXD
ofileXR=variableXD+ '.anom.'+outputVar+fileNameXD.split(inputVar)[1]
new_filename_XR = resultsDir+ofileXR
daXR.to_netcdf(path=new_filename_XR)
daXR.close()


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





