#!/bin/sh
# alle Schnittbilder rechnen, erst die mittleren: sh alle.sh ORDNER
for n in 4 2 5 3 6 1 0; do for a in pflanze tier; do [ -f "$1/$a-$n.png" ] || python3 zelle.py $a $n 28 1280 "$1/$a-$n.png" > "$1/$a-$n.log" 2>&1; done; done
