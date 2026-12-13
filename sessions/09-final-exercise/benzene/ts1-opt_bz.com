%chk=ts1-opt_bz.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) opt=(ts,calcfc,noeigentest) freq scrf=(smd,solvent=benzene) geom=check guess=read

ts1 opt TS en benceno

0 1

