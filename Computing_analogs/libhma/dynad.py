import sys
sys.path.insert(1, '/home/maria/Documents/MyPythonLibrary/')
import climbasis as climb
import domain as dom
import numpy as np
import random


#########
## Gridded observational products and reanalysis
#########
def climAnalogs_2fields_ref(monthlyValuesX,monthlyValuesY,monthlyValuesXAn,domainXAn,year,Na,Ns,Nr,iyrAn,fyrAn,interval,uncertainty=False):
    '''
    Computed dynamical constructed analogs
    Parameters:
    -monthlyValuesX: dynamical field as target (SLP, geopotential...)
    -monthlyValuesY: associated field to be dynamically constructed ( temperature,snow cover, precipitation...)
    -monthlyValuesXref: dynamical field to pick/select the analogs (SLP piControl, SLP detrended, SLP original)
    -year: target year
    -Na,Ns,Nr: number of analogs, subsample, iterations for random subsample
    -iyrAn,fyrAn: period of choosing analogs, it can be different from field period anomalies( iyrAnom,fyrAnom)
    -interval: Interval of years around the target mon/year that are not considered
    -uncertainty: in case you want to save the random subsample to make a Montecarlo test for statistical significante (see O'Reilly et al. 2017 for details)
    
    >Application:
    Following Deser et al. 2016 methodology for CESM-LE large ensemble and NOAAv2c reanalysis:
    ##Dynamical adjustment
    Xh_year=[]
    Yh_year=[]
    for year in np.arange(iyrAnom,fyrAnom+1,1):
        Xh,Yh=climAnalogs_2fields_ref(monthlyValuesX=anomsX,monthlyValuesY=anomsYpiC,monthlyValuesXAn=anomsXpiC,
                                      domainXAn=domainXAn,year=year,Na=Na,Ns=Ns,Nr=Nr,
                                      iyrAn=iyrpiC,fyrAn=fyrpiC,interval=1,uncertainty=False)

        Xh_year.append(Xh)
        Yh_year.append(Yh)
    '''
    #print(Na,Ns,Nr,iyr,fyr)
    #print(" I.- Preparing the data for computation : matrix form time x m (m=nlatxnlon) \n ")
    datax=monthlyValuesX.values; dx=monthlyValuesX.shape;nlonx=dx[2];nlatx=dx[1];ntx=dx[0];nsx=nlonx*nlatx
    X=datax.reshape(ntx,nsx)
    
    datay=monthlyValuesY.values;dy=monthlyValuesY.shape;nlony=dy[2];nlaty=dy[1];nty=dy[0];nsy=nlony*nlaty
    Y=datay.reshape(nty,nsy)
    
    dataxAn=monthlyValuesXAn.values; dxAn=monthlyValuesXAn.shape;nlonxAn=dxAn[2];nlatxAn=dxAn[1];ntxAn=dxAn[0];nsxAn=nlonxAn*nlatxAn
    XAn=dataxAn.reshape(ntxAn,nsxAn)
  #  print(X.shape) 
    ##II.-Target field (Xt SLP jan 1979)
    #print(year)
    Xt_xarray=monthlyValuesX.sel(time=str(year))[0,:,:]
    Xt=Xt_xarray.values.reshape(nsx)
    
    Yt_xarray=monthlyValuesY.sel(time=str(year))[0,:,:]
    Yt=Yt_xarray.values.reshape(nsy)
    #
    ##III.- Euclidean distance
    distList=[] ## Contains the values of the euclidean distance (r=2) between jan 1979 and all jan (1980-1998)
    orderList=[]
    for i in np.arange(iyrAn,fyrAn+1,1):
        tmp= np.linalg.norm(dom.field_dom(monthlyValuesX.sel(time=str(year)),domainXAn).values-dom.field_dom(monthlyValuesXAn.sel(time=str(i)),domainXAn).values)
        #print(len(dom.field_dom(monthlyValuesX.sel(time=str(year)),domainXAn).values))
        distList.append(tmp)
        orderList.append(i)
    f=list(zip(distList,orderList))
    f_order=sorted(f, key=lambda x: x[0]) ## x[0] is distList elements: Ordering monthly fields by ascending order of their Euclidean distance to the target field
    ##Taking only the year analogs
    allyears= [x[1] for x in f_order]
    interval=interval
    forbiddenyears=(np.arange(year-interval,year+interval+1,1)).tolist()
    #print('Year',year,'Filter',forbiddenyears) # In this way we remove already the year itself
    allyears_filter=[x for x in allyears if x not in forbiddenyears]
    #print(allyears_filter)
    years_analogs_counter=[]
    years_analogs_counter= allyears_filter[:Na]
    #print(years_analogs_counter)
    #
    #IV.- Construction column vector of selected Na analogs for X and Y with Na x 1 dimension \n \n')
    ##Constructing column vector of slected Na analogs for X and Y
    Xc_colVector_Na=[]
    Yc_colVector_Na=[]
    for i in years_analogs_counter:
        tmp1=monthlyValuesXAn.sel(time=str(i))[0,:,:]#.values
        tmp2=monthlyValuesY.sel(time=str(i))[0,:,:] #extra dimension when selecting xarray
        Xc_colVector_Na.append(tmp1)
        Yc_colVector_Na.append(tmp2)
    #print(len(Xc_colVector_Na),len(Yc_colVector_Na),'\n \n')
    #V.-  Resample randomly Ns analogs from Na (col vector Ns x 1 ). Do this process Nr times \n \n')
    #Pass the list to the first argument and the number of elements you want to get to the second argument. A list is returned
    Ns=Ns;Nr=Nr
    #print('Ns:',Ns,'Nr:',Nr,'\n \n')
    Xc_colVector_Ns_Nr=[]
    Yc_colVector_Ns_Nr=[]
    for i in range(Nr):
        Xc_colVector_Ns,Yc_colVector_Ns=zip(*random.sample(list(zip(Xc_colVector_Na, Yc_colVector_Na)), Ns))
        Xc_array=np.asarray(Xc_colVector_Ns)
        Xc=Xc_array.reshape(Ns,nsx)
        Yc_array=np.asarray(Yc_colVector_Ns)
        Yc=Yc_array.reshape(Ns,nsy)
        #Compute the (Moore-Penrose) pseudo-inverse of a matrix to get beta
        pseudoMP=np.linalg.pinv(Xc.T) # Dimension of matrix Xc are opposite (only by construction of code, algebra doesn't change)
        beta=np.dot(pseudoMP,Xt)
        Xca=np.dot(Xc.T,beta)
        ## Beta coefficients are applied to Ns Y patterns
        Yca=np.dot(Yc.T,beta)
        Xc_colVector_Ns_Nr.append(Xca)
        Yc_colVector_Ns_Nr.append(Yca)

    Xc_colVector_Ns_Nr_mean=np.mean(np.asarray(Xc_colVector_Ns_Nr),axis=0) ##Xc_colVector_Ns_Nr.shape =(Nr,Ns,nsx)
    Yc_colVector_Ns_Nr_mean=np.mean(np.asarray(Yc_colVector_Ns_Nr),axis=0) ##Xc_colVector_Ns_Nr.shape =(Nr,Ns,nsx)

    Xca_avg=np.asarray(Xc_colVector_Ns_Nr_mean)
    Yca_avg=np.asarray(Yc_colVector_Ns_Nr_mean)

    Xca_Nr=np.asarray(Xc_colVector_Ns_Nr)
    Yca_Nr=np.asarray(Yc_colVector_Ns_Nr)

    #VI.- Finally, convert them to a nlatxnlon grid. \n \n Return: Xh, Yh (nlatxnlon) january 1979 analogs
    Xh=Xca_avg.reshape(nlatx,nlonx)
    Yh=Yca_avg.reshape(nlaty,nlony)
    Xh_Nr=Xca_Nr.reshape(Nr,nlatx,nlonx)
    Yh_Nr=Yca_Nr.reshape(Nr,nlaty,nlony)
    if uncertainty==True:
        return Xh,Yh,Xh_Nr,Yh_Nr
    else:
        return Xh,Yh


##############################
#Using piControl
##############################

def climAnalogs_piC_2fields(monthlyValuesXpic,monthlyValuesX,monthlyValuesYpic,year,Na,Ns,Nr,iyrpiC,fyrpiC):
 #  I.- Preparing the data for computation : matrix form time x m (m=nlatxnlon)
    print(Na,Ns,Nr)
    dataxpic=monthlyValuesXpic.values; dxpic=monthlyValuesXpic.shape
    nlonxpic=dxpic[2];nlatxpic=dxpic[1];ntxpic=dxpic[0];nsxpic=nlonxpic*nlatxpic
    Xpic=dataxpic.reshape(ntxpic,nsxpic)

    datax=monthlyValuesX.values; dx=monthlyValuesX.shape;nlonx=dx[2];nlatx=dx[1];ntx=dx[0];nsx=nlonx*nlatx
    X=datax.reshape(ntx,nsx)

    dataypic=monthlyValuesYpic.values;dypic=monthlyValuesYpic.shape
    nlonypic=dypic[2];nlatypic=dypic[1];ntypic=dypic[0];nsypic=nlonypic*nlatypic
    Ypic=dataypic.reshape(ntypic,nsypic)

   # "II.- Target field
    Xt_xarray=monthlyValuesX.sel(time=str(year))[0,:,:]
    Xt=Xt_xarray.values.reshape(nsx)

    ##III.- Euclidean distance
    distList=[] ## Contains the values of the euclidean distance 
    orderList=[] ## Contains the years associated of the euclidean distance values 
    for i in np.arange(iyrpiC,fyrpiC,1):
        tmp= np.linalg.norm(monthlyValuesX.sel(time=str(year)).values-monthlyValuesXpic.sel(time=str(i)).values)
        distList.append(tmp)
        orderList.append(i)
    f=list(zip(distList,orderList))
    f_order=sorted(f, key=lambda x: x[0]) ## x[0] is distList elements: Ordering monthly fields by ascending order of their Euclidean distance to the target field
    #print('Taking closest Na=',Na,'analogs of the list Euc.Dist (1st element removed) \n')
    Na=Na
    f_ca=f_order[1:Na+1] #Remove the first field as it is itself with dist=0.0, always in the first position (to improve by removing also the five years aroundm maybe)
    ##Taking only the year analogs
    years_analogs_counter= [x[1] for x in f_ca] ##x[1] taking the 2nd element of the list (counter), the year analogs
    #type(years_analogs)
    #print('Year analogs are selected')
    #print(np.asarray(years_analogs_counter),'\n \n') ##Just to see which real years are the analogs
    #IV.- Construction column vector of selected Na analogs for X and Y with Na x 1 dimension
    ##Constructing column vector of slected Na analogs for X and Y
    Xc_colVector_Na=[]
    Yc_colVector_Na=[]
    for i in years_analogs_counter:
        tmp1=monthlyValuesXpic.sel(time=str(i))[0,:,:]#.values
        tmp2=monthlyValuesYpic.sel(time=str(i))[0,:,:] #extra dimension when selecting xarray
        Xc_colVector_Na.append(tmp1)
        Yc_colVector_Na.append(tmp2)
    #print(len(Xc_colVector_Na),len(Yc_colVector_Na),'\n \n')
    #V.-Resample randomly Ns analogs from Na (col vector Ns x 1 ). Do this process Nr times
    Ns=Ns;Nr=Nr
    #print('Ns:',Ns,'Nr:',Nr,'\n \n')
    Xc_colVector_Ns_Nr=[]
    Yc_colVector_Ns_Nr=[]
    for i in range(Nr):
        Xc_colVector_Ns,Yc_colVector_Ns=zip(*random.sample(list(zip(Xc_colVector_Na, Yc_colVector_Na)), Ns))
        Xc_array=np.asarray(Xc_colVector_Ns)
        Xc=Xc_array.reshape(Ns,nsxpic)
        Yc_array=np.asarray(Yc_colVector_Ns)
        Yc=Yc_array.reshape(Ns,nsypic)
        #Compute the (Moore-Penrose) pseudo-inverse of a matrix to get beta
        pseudoMP=np.linalg.pinv(Xc.T) # Dimension of matrix Xc are opposite (only by construction of code, algebra doesn't change)
        beta=np.dot(pseudoMP,Xt)
        Xca=np.dot(Xc.T,beta)
        ## Beta coefficients are applied to Ns Y patterns
        Yca=np.dot(Yc.T,beta)
        Xc_colVector_Ns_Nr.append(Xca)
        Yc_colVector_Ns_Nr.append(Yca)
    Xc_colVector_Ns_Nr_mean=np.mean(np.asarray(Xc_colVector_Ns_Nr),axis=0) ##Xc_colVector_Ns_Nr.shape =(Nr,Ns,nsx)
    Yc_colVector_Ns_Nr_mean=np.mean(np.asarray(Yc_colVector_Ns_Nr),axis=0) ##Xc_colVector_Ns_Nr.shape =(Nr,Ns,nsx)
    Xca_avg=np.asarray(Xc_colVector_Ns_Nr_mean)
   #Xca_avg.shape
    Yca_avg=np.asarray(Yc_colVector_Ns_Nr_mean)
    Yca_avg.shape
   # print('VIII.- Finally, convert them to a nlatxnlon grid. \n \n Return: Xh, Yh (nlatxnlon) january 1979 analogs')
    Xh=Xca_avg.reshape(nlatxpic,nlonxpic)
    Yh=Yca_avg.reshape(nlatypic,nlonypic)
    return Xh,Yh


