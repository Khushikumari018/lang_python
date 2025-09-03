import os
folder_name = "Tables"
if not os.path.exists(folder_name):
    os.mkdir(folder_name)
for num in range(2,21):
    file_name=f"Table_of_{num}.txt"
    file_path = os.path.join(folder_name,file_name)
    with open(file_path,"w") as f:
        for i in range(1,11):
            line=f"{num} x {i} = {num*i}\n"
            f.write(line)
print("Multiplication tables saved in the 'Tables' folder!")