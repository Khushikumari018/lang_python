source_file = "./7/this.txt"
destination_file = "./7/this_copy.txt"

with open(source_file, "r") as src,open(destination_file,"w") as dest:
   content = src.read()
   dest.write(content)
print(f"{source_file} has been copied to {destination_file}")