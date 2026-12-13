%chk=sep_gas.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) opt=modredundant geom=check guess=read

SEP 2D d(4-6) x d(10-11) from product I

0 1

B 4 6 S 7 0.25
B 10 11 S 7 0.25

