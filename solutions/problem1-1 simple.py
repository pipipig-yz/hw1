imageWid=256
imageLen=256
ColorChannel=3

#binray read the raw file 
with open("Project1_Files/Images/building2_color.raw","br") as f:
    raw=f.read()

index=0
InputData=[]#creating a three channel table for data with wid and len
for i in range(imageWid):
    row=[]
    for j in range(imageLen):
        pixel=[]
        for chanels in range(ColorChannel):
    
            pixel.append(raw[index])#put RGB value in to each pixel
            index+=1
        row.append(pixel)
    InputData.append(row)

#creating a output data while putting gray pixel into it
OutputData=[]
for i in range(imageWid):
    row=[]
    for j in range(imageLen):
        pixel=int(InputData[i][j][0]*0.299+InputData[i][j][1]*0.587+InputData[i][j][2]*0.114)
        
        row.append(pixel)
    OutputData.append(row)

#write the output data into a raw file
with open("output/output_1-1_building2_gray","bw") as f:
    for i in range(imageWid):
        for j in range(imageLen):
            f.write(bytes([OutputData[i][j]]))


#use np and PIL to transform to PNG for display
import numpy as np
from PIL import Image
imgarry=np.array(OutputData,dtype=np.uint8)
img=Image.fromarray(imgarry)
img.show()
# print(OutputData[200][30])