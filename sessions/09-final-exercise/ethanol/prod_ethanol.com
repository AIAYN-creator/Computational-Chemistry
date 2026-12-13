%chk=prod_ethanol.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) opt freq scrf=(smd,solvent=ethanol) geom=check guess=read

prod ethanol SMD opt freq

0 1

