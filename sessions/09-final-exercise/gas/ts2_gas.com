%chk=ts2_gas.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) opt=(ts,calcfc,noeigentest) freq geom=(check,newredundant) guess=read

TS-I endo-ring gas from frozen

0 1

