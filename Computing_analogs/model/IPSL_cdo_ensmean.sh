'''
To apply in resultsDir directory
'''
for var in tas psl;do
for decomp in dyntot residtot;do
#cdo ensmean ${var}.anom.${decomp}_IPSL-CM6A-LR_historical_*_HMA_196301_201412_Na150_Ns100_Nr50_piC165.nc ${var}.anom.${decomp}_IPSL-CM6A-LR_historical_EM_HMA_196301_201412_Na150_Ns100_Nr50_piC165.nc
cdo ensmean ${var}.anom.${decomp}_IPSL-CM6A-LR_historical_*_HMA_196301_201412_Na15_Ns10_Nr5_piC165.nc ${var}.anom.${decomp}_IPSL-CM6A-LR_historical_EM_HMA_196301_201412_Na15_Ns10_Nr5_piC165.nc
done
done

