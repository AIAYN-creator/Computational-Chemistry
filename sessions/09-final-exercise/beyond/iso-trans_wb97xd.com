%chk=iso-trans_wb97xd.chk
%mem=4GB
%nprocshared=6
#p wB97XD/6-31+G(d) geom=check guess=read

iso-trans wB97XD SP

0 1

