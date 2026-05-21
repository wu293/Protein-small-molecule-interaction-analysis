import os
import shutil
import glob
import re

base_dir = "/Users/yun/Desktop/RESULT"
protein_dir = os.path.join(base_dir, "pdb")
ligand_dir = os.path.join(base_dir, "substrates")
output_root = os.path.join(base_dir, "integrated_results") 

os.makedirs(output_root, exist_ok=True)

# Obtain the list of all protein files (B1.pdb to B7.pdb)
protein_files = {f.replace(".pdb", ""): os.path.join(protein_dir, f) 
                 for f in os.listdir(protein_dir) if f.endswith(".pdb") and f.startswith("B")}

# Obtain all ligand files and establish a mapping from numbers to paths
ligand_files = {}
ligand_pattern = re.compile(r'^(\d+)_')  # Match the number at the beginning
for f in os.listdir(ligand_dir):
    if f.endswith(".sdf"):
        m = ligand_pattern.match(f)
        if m:
            lig_id = m.group(1)   
            ligand_files[lig_id] = os.path.join(ligand_dir, f)
        else:
            print(f"Warning: The format of the ligand file name does not meet expectations:{f}")

# Traverse all the proteins
for protein_id, protein_path in protein_files.items():
    protein_num = protein_id[1:]   # "B1" -> "1"
    protein_result_dir = os.path.join(base_dir, protein_id)
    if not os.path.isdir(protein_result_dir):
        print(f"skip {protein_id}:The result directory does not exist {protein_result_dir}")
        continue
    
    # Traverse all the B1-number subfolders under this protein
    for ligand_id in ligand_files.keys():
        subfolder_name = f"{protein_id}-{ligand_id}"   # e.g., "B1-60"
        subfolder_path = os.path.join(protein_result_dir, subfolder_name)
        if not os.path.isdir(subfolder_path):
            print(f"Warning: Missing {subfolder_name},skip")
            continue
        
        # find rank1.sdf file（File names start with "rank1_"）
        rank1_candidates = glob.glob(os.path.join(subfolder_path, "rank1_*.sdf"))
        if not rank1_candidates:
            print(f"error:  rank1_*.sdf not found in {subfolder_path} ")
            continue
        rank1_path = rank1_candidates[0]   # pick the first one
        
        # Create a target subdirectory：integrated_results/B1_ligand60
        target_name = f"{protein_id}_ligand{ligand_id}"
        target_dir = os.path.join(output_root, target_name)
        os.makedirs(target_dir, exist_ok=True)
        
        shutil.copy2(protein_path, os.path.join(target_dir, "protein.pdb"))
        shutil.copy2(ligand_files[ligand_id], os.path.join(target_dir, "ligand.sdf"))
        shutil.copy2(rank1_path, os.path.join(target_dir, "rank1.sdf"))
        
        print(f"integrated {target_name}")

print("Integration completed")