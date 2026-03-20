imageWid=256
imageLen=256
ColorChannel=3


InputData=[]#creating a three channel table for data with wid and len
for i in range(imageWid):
    row=[]
    for j in range(imageLen):
        pixel=[]
        for chanels in range(ColorChannel):
            pixel.append(0)
        row.append(pixel)
    InputData.append(row)

OutputData=[]#creating a single channel table for output data with same wid and len
for i in range(imageWid):
    row=[]
    for j in range(imageLen):
        pixel=0
        
        row.append(pixel)
    OutputData.append(row)

with open("Project1_Files/Images/building2_color.raw","br") as f:
    raw=f.read()#binray read the raw file 

index=0
for i in range(imageWid):
    
    for j in range(imageLen):
        
        for chanels in range(ColorChannel):
            InputData[i][j][chanels]=raw[index]#put RGB value in to each pixel
            index+=1

#put grayed value into output table
for i in range(imageWid):
    for j in range(imageLen):
        #coverting RGB into Grayscale value
        OutputData[i][j]=int(InputData[i][j][0]*0.299+InputData[i][j][1]*0.587+InputData[i][j][2]*0.114)
        


with open("output/output_1-1_building2_gray","bw") as f:#write the output data into a raw file
    for i in range(imageWid):
        for j in range(imageLen):
            f.write(bytes([OutputData[i][j]]))


#use np and PIL to transform to PNG
import numpy as np
from PIL import Image
imgarry=np.array(OutputData,dtype=np.uint8)
img=Image.fromarray(imgarry)
img.show()
# print(OutputData[200][30])