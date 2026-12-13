for f in "$@"; do
awk -v F="$f" '
  /Standard orientation/ { g=1; skip=4; n=0; next }
  g && skip>0            { skip--; next }
  g && /-----/           { g=0; next }
  g                      { n++; Z[n]=$2; X[n]=$4" "$5" "$6; next }
  /Frequencies --/ && !fr { fr=1; nu=$3; N=n; for(i=1;i<=n;i++){ GZ[i]=Z[i]; GX[i]=X[i] } }
  fr==1 && /Atom +AN/     { fr=2; k=0; next }
  fr==2 && k<N            { k++; V[k]=$3" "$4" "$5; if(k==N) fr=3 }
  END { printf "# %s nu=%s N=%d\n", F, nu, N
        for(i=1;i<=N;i++) print GZ[i], GX[i], V[i] }
' "$f"
done
