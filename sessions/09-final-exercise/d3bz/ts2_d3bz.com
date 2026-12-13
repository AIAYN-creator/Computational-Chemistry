%chk=ts2_d3bz.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) EmpiricalDispersion=GD3BJ scrf=(smd,solvent=benzene) geom=check guess=read

ts2 D3BJ SMD benzene SP

0 1

