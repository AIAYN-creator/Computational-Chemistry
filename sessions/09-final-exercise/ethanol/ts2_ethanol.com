%chk=ts2_ethanol.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) opt=(ts,calcfc,noeigentest) freq scrf=(smd,solvent=ethanol) geom=check guess=read

TS-I endo-ring ethanol SMD

0 1

