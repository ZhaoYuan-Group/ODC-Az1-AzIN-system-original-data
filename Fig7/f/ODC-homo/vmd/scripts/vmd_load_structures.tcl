set dir "H:/ODC-ORN-RAMD/MD/lyp-HN/md/caver_output/4/inputs"

mol load pdb ${dir}/odc-orn.pdb

after idle { 
  mol representation NewCartoon 
  mol delrep 0 top
  mol addrep top
  mol modcolor 0 top "ColorID" 8
} 

