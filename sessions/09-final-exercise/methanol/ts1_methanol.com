%chk=ts1_methanol.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) opt=(ts,calcfc,noeigentest) freq scrf=(smd,solvent=methanol) geom=check guess=read

TS-I endo-NO2 methanol SMD

0 1

