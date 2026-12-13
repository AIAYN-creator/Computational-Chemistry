%chk=ts4_methanol.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) opt=(ts,calcfc,noeigentest) freq scrf=(smd,solvent=methanol) geom=check guess=read

TS-II endo-ring methanol SMD

0 1

