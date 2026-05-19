import subprocess
from config import pathConfig

tempsList = subprocess.check_output(['ls',f'{pathConfig.temps_path}'],text=True).split()
print(tempsList)
if tempsList:
    for temp in tempsList:
        clearRes = subprocess.check_output(['rm','-rf',fr'{pathConfig.temps_path}/{temp}'],text=True)
        print(clearRes)
else:
    print(1)
