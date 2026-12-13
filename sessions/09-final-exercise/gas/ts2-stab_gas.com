%chk=ts2-stab_gas.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) stable=opt geom=check guess=read

stability TS-I endo-ring gas

0 1

