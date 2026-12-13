%chk=prod-II_methanol.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) freq scrf=(smd,solvent=methanol) geom=check guess=read

product II methanol freq

0 1

