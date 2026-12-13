%chk=iso-trans_d3.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) EmpiricalDispersion=GD3BJ geom=check guess=read

iso-trans B3LYP-D3 SP

0 1

