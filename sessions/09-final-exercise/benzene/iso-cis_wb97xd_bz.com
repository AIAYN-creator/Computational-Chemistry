%chk=iso-cis_wb97xd_bz.chk
%mem=4GB
%nprocshared=6
#p wB97XD/6-31+G(d) scrf=(smd,solvent=benzene) geom=check guess=read

iso-cis wb97xd SMD benzene SP

0 1

