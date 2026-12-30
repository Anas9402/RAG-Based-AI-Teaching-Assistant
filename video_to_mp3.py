import os
import subprocess
files = os.listdir("videos")

for file in files:
    tutorial_number = file.split("#")[1].split(".")[0]
    file_name = file.split("｜")[0].strip() 
    file_name = file_name.split(" - ", 1)[1]
    print(tutorial_number,file_name)
    subprocess.run(['ffmpeg','-i',f"videos/{file}",f"audios/{tutorial_number}_{file_name}.mp3"])