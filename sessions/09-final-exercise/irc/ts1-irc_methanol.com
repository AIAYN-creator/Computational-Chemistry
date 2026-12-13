%chk=ts1-irc_methanol.chk
%mem=4GB
%nprocshared=6
#p B3LYP/6-31+G(d) irc=(rcfc,lqa,maxpoints=60,stepsize=5) scrf=(smd,solvent=methanol) geom=check guess=read

IRC TS-I MeOH

0 1

