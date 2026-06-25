#set dir "H:/ODC-ORN-RAMD/MD/lyp-HN/md/caver_output/5/inputs"

mol load pdb ../data/odc-az1-orn.pdb

after idle { 
  mol representation NewCartoon 
  mol delrep 0 top
  mol addrep top
  mol modcolor 0 top "ColorID" 8
} 

