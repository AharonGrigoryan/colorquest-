cd "$(dirname "$0")"; export EP=pup; k=0; for n in "$@"; do (python3 pup.py st pup/a$k.png $n 2>&1 | grep -vi fontconfig | tail -6) & k=$((k+1)); done; wait
