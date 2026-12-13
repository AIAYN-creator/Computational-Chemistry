%chk=ts1-irc_benzene.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) irc=(rcfc,lqa,maxpoints=60,stepsize=5) scrf=(smd,solvent=benzene) geom=check guess=read

IRC TS-I benceno

0 1

