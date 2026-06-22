import os
import subprocess

files = os.listdir("TheKnowledgeVideo")

for fName in files:
    # print(fName)
    lecNo = fName.split("-")[0].rstrip()
    # print(lecNo)

    if(lecNo in ("01","02","03","04","05","07","10")):
        fileName = fName.split("：")[1].split(".webm")[0].lstrip()
    else:
        fileName = fName.split("OSHO")[1].split(".webm")[0].lstrip()        
    print(lecNo,fileName)
    subprocess.run(["ffmpeg","-i",f"TheKnowledgeVideo/{fName}",f"TheKnowledgeAudio/{lecNo}_{fileName}.mp3"])