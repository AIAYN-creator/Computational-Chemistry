%chk=ts1-irc_gas.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) irc=(rcfc,lqa,maxpoints=40,stepsize=5) geom=check guess=read

IRC TS-I endo-NO2 gas

0 1

