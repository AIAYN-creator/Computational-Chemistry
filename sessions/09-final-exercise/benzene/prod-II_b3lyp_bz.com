%chk=prod-II_b3lyp_bz.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) scrf=(smd,solvent=benzene) geom=check guess=read

prod-II b3lyp SMD benzene SP

0 1

