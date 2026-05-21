import os
import glob
import subprocess
import csv
from Bio.PDB import PDBParser

def get_ligand_resname(pdb_file, ligand_chain='B'):
    """extract the name of the first residue of the ligand chain"""
    parser = PDBParser(QUIET=True)
    try:
        structure = parser.get_structure("complex", pdb_file)
        for model in structure:
            for chain in model:
                if chain.id == ligand_chain:
                    for residue in chain:
                        return residue.resname
    except:
        pass
    return None

input_dir = "/Users/yun/Desktop/RESULT/complex_pdbs"
output_csv = "/Users/yun/Desktop/prodigy_summary.csv"
results = []

pdb_files = glob.glob(os.path.join(input_dir, "*.pdb"))
print(f"found {len(pdb_files)} PDB files")

for pdb_file in pdb_files:
    base_name = os.path.basename(pdb_file).replace(".pdb", "")
    resname = get_ligand_resname(pdb_file, 'B')
    if not resname:
        print(f"skip {base_name}: Ligand residue names cannot be extracted")
        continue
    
    cmd = f'prodigy_lig -c A B:{resname} -i "{pdb_file}"'
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        if result.returncode != 0:
            print(f"error! {base_name} run failed (returncode {result.returncode})")
            continue
        
        output = result.stdout.strip()
        lines = output.split('\n')
        if len(lines) >= 2:
            fields = lines[1].split('\t')
            if len(fields) >= 2:
                dg_str = fields[-1].strip()
                try:
                    dg = float(dg_str)
                    results.append([base_name, f"{dg:.2f}"])
                    print(f"✓ {base_name} : {dg:.2f} kcal/mol")
                except ValueError:
                    print(f"warning! {base_name} Numerical analysis failed: '{dg_str}'")
            else:
                print(f"warning! {base_name} The format of the second line is abnormal: {lines[1]}")
        else:
            print(f"warning! {base_name} output lines is insufficient: {len(lines)}")
    except subprocess.TimeoutExpired:
        print(f"error! {base_name} overtime")
    except Exception as e:
        print(f"error! {base_name} exception: {e}")

with open(output_csv, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["complex", "dG_kcal_mol"])
    writer.writerows(results)

print(f"\nSuccessfully collect  {len(results)} resultst, save it to {output_csv}")