'''
for member in $(cat member.txt);do
  echo $member
  python IPSL_mon_to_fullnetcdf.py ${member}
done

'''
import sys
sys.path.insert(1, '/home/mmenegoz/travaux_martin/Analog/ClimAnag/')
import climbasis as climb
from climbasis import *
import domain as dom
import myplot
from myplot import *


decomp='dyntot'
member=sys.argv[1]
exp=sys.argv[2]
var=sys.argv[3]
#expname='IPSL-CM6A-LR.'+exp+'.1850.2014.psl.MA.'+var+'.NH.150.20.50'
#expname='IPSL-CM6A-LR.'+exp+'.1850.2014.psl.MA.'+var+'.NH.150.50.50'
#expname='IPSL-CM6A-LR.'+exp+'.1850.2014.psl.MA.'+var+'.NH.150.100.50'
#expname='IPSL-CM6A-LR.'+exp+'.1850.2014.psl.MA.'+var+'.MA.150.100.50'
#expname='IPSL-CM6A-LR.'+exp+'.2015.2100.psl.MA.tas.HMA.150.100.50'
expname='IPSL-CM6A-LR.'+exp+'.2015.2100.psl.MA.'+var+'.NH.150.100.50'
#expname='IPSL-CM6A-LR.'+exp+'.1850.2014.psl.MA.tas.HMA.150.100.50'
#expname='IPSL-CM6A-LR.historical.1850.2014.psl.MA.tas.HMA.150.100.50'
info=expname.split('.')
model=info[0]
#exp=info[1]
iyrpiC=info[2]
fyrpiC=info[3]
#piC=str(int(fyrpiC)-int(iyrpiC)+1)
piC='165' # only used for the name of the file
variableX=info[4]
domainX=info[5]
variableY=info[6]
domainY=info[7]
Na=str(info[8])
Ns=str(info[9])
Nr=str(info[10])

#exp='historical'
#iyr=1850 #iyr=1963
#fyr=2014
iyr=2015 #iyr=1963
fyr=2100
###
sourceData='/data/mmenegoz/Analog/'
sourceDataAn=sourceData+expname+'/MonAnalogs/'

parent_dir='/data/mmenegoz/Analog/'+expname
directory='ncAnalogs/'

path=os.path.join(parent_dir,directory)
try:
    if not os.path.exists(path):
        os.mkdir(path)
except OSError as error:
    print(error)

resultsDir=path
#--------------------------------------------
calendar_mon_analogsX=[]
calendar_mon_analogsX=glob.glob(sourceDataAn+variableX+'.anom.'+decomp+'_mon*_'+model+'_'+exp+'_'+member+'_'+domainX+'_'+str(iyr)+'_'+str(fyr)+'_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_piC'+piC+'.nc')
print(sourceDataAn+variableX+'.anom.'+decomp+'_mon*_'+model+'_'+exp+'_'+member+'_'+domainX+'_'+str(iyr)+'_'+str(fyr)+'_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_piC'+piC+'.nc')
calendar_mon_analogsX=sorted(calendar_mon_analogsX,key=str.lower)

calendar_anomsX=[]
for fileName in calendar_mon_analogsX:
    fX=xr.open_dataset(fileName)[variableX]
    calendar_anomsX.append(fX)

calendar_mon_analogsY=[]
calendar_mon_analogsY=glob.glob(sourceDataAn+variableY+'.anom.'+decomp+'_mon*_'+model+'_'+exp+'_'+member+'_'+domainY+'_'+str(iyr)+'_'+str(fyr)+'_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_piC'+piC+'.nc')
calendar_mon_analogsY=sorted(calendar_mon_analogsY,key=str.lower)

calendar_anomsY=[]
for fileName in calendar_mon_analogsY:
    fY=xr.open_dataset(fileName)[variableY]
    calendar_anomsY.append(fY)

#------------------------------------------------
#iyr=int(calendar_anomsY[0].time[0].dt.year.values)
##fyr=int(calendar_anomsY[0].time[-1].dt.year.values)
nyr=fyr-iyr+1
time_ar=pd.date_range(start=str(iyr)+'-01',end=str(fyr+1)+'-01',freq='M')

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

##Saving
###
##Variable X
###
ofileNameX=variableX+'.anom.'+decomp+'_'+model+'_'+exp+'_'+member+'_'+domainX+'_'+str(iyr)+'01_'+str(fyr)+'12_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_piC'+piC+'.nc'
print(ofileNameX)

dsX= xr.DataArray(data=monthly_anomsX_ar,dims=["time",latX,lonX],
                  coords=[time_ar,calendar_anomsX[0].coords[latX].values,calendar_anomsX[0].coords[lonX].values])
dsX.name= variableX
dsX.attrs['long_name'] = variableX + decomp
dsX.attrs['units'] = calendar_anomsX[0].units
new_filenameX = resultsDir+ofileNameX
dsX.to_netcdf(path=new_filenameX)
dsX.close()
print ('finished saving')


###
##variableY
###
ofileNameY=variableY+'.anom.'+decomp+'_'+model+'_'+exp+'_'+member+'_'+domainY+'_'+str(iyr)+'01_'+str(fyr)+'12_Na'+Na+'_Ns'+Ns+'_Nr'+Nr+'_piC'+piC+'.nc'
print(ofileNameY)

dsY= xr.DataArray(data=monthly_anomsY_ar,dims=["time",latY,lonY],
                  coords=[time_ar,calendar_anomsY[0].coords[latY].values,calendar_anomsY[0].coords[lonY].values])
dsY.name= variableY
dsY.attrs['long_name'] = variableY + decomp
dsY.attrs['units'] = calendar_anomsY[0].units
new_filenameY = resultsDir+ofileNameY
dsY.to_netcdf(path=new_filenameY)
dsY.close()
print ('finished saving')






