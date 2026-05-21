import os, glob

input_root = "/Users/yun/Desktop/RESULT/integrated_results"
import os, glob


input_root = "/Users/yun/Desktop/RESULT/integrated_results"
# Output directory storing the merged PDB complex
output_dir = "/Users/yun/Desktop/RESULT/complex_pdbs"

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Get each complex subfolder
subdirs = glob.glob(os.path.join(input_root, "*/"))

total = 0
for subdir in subdirs:
    complex_name = os.path.basename(subdir.rstrip("/"))
    protein_file = os.path.join(subdir, "protein.pdb")
    rank1_file = glob.glob(os.path.join(subdir, "rank1.sdf"))
    if not rank1_file:
        print(f"skip {complex_name}: not found rank1.sdf")
        continue
    rank1_file = rank1_file[0]
    output_file = os.path.join(output_dir, f"{complex_name}_complex.pdb")
    
    try:
        cmd.load(protein_file, "protein")
        cmd.load(rank1_file, "ligand", format="sdf")
        cmd.alter("protein", "chain='A'")
        cmd.alter("ligand", "chain='B'")
        cmd.create("complex", "protein or ligand")
        cmd.save(output_file, "complex")
        cmd.delete("all")
        print(f"created: {output_file}")
        total += 1
    except Exception as e:
        print(f"An error occurred when handling  {complex_name} : {e}")

print(f"A total of {total} complex PDB files were generated ")