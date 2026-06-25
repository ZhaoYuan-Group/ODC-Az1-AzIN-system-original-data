#!/bin/bash

for i in $(seq 25.5 0.5 55.5)
do
    # 25.5 -> 25-5
    # 26.0 -> 26-0
    win=$(printf "%.1f" $i | sed 's/\./-/')

    cat > cpptraj_${win}.in << EOF
parm model.prmtop

trajin ${win}_15.cdf
trajin ${win}_15Bu.cdf

autoimage :1-528
rms first :1-528@CA,C,N,O

trajout ./traj-out/${win}.nc netcdf nobox

run
EOF

    echo "Generated cpptraj_${win}.in"

done
