%chk=iso-trans_d3bz.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) EmpiricalDispersion=GD3BJ scrf=(smd,solvent=benzene) geom=check guess=read

iso-trans D3BJ SMD benzene SP

0 1

