#questions: numpy use? file photo path#can't open raw file, library of numpy and pil? environment?requirement?




ImageWidth=512#image widthe and length can be changed if it is not a square photo
ImageLength=512
ColorChannel=3# reserved for grayscale or more channel



InputData=[]#load photo in to RGB channels
for i in range (ImageLength):
    row=[]
    for j in range (ImageWidth):
        pixel=[]
        for channel in range (ColorChannel):
            pixel.append(0)#frist set the RGB value to 0
        row.append(pixel)
    InputData.append(row)

OutputData=[]#creat output photo 
for i in range (ImageLength):
    row=[]
    for j in range (ImageWidth):
        pixel=[]
        for channel in range (ColorChannel):
            pixel.append(0)#frist set the RGB value to 0
        row.append(pixel)
    OutputData.append(row)


with open("Project1_Files/Images/F-16.raw","rb") as f: #import photo as binary read binary photo path?????when submit
    raw=f.read()#raw is the binay of photo

index=0 #the pointer when reading the photo
for i in range (ImageLength):
    for j in range (ImageWidth):#go over all the pixel
        for channel in range (ColorChannel):
            InputData[i][j][channel]=raw[index] #load the rgb value in the inputimage
            index+=1



#here is the algorithm of changing the image
index=0 #the pointer when reading the photo
for i in range (ImageLength):
    for j in range (ImageWidth):#go over all the pixel
        for channel in range (ColorChannel):
            OutputData[i][j][channel]=255-InputData[i][j][channel]
            index+=1


with open("output/output_F-16_negative.raw","wb") as o:
    for i in range (ImageLength):
        for j in range (ImageWidth):#go over all the pixel
            for channel in range (ColorChannel):
                o.write(bytes([OutputData[i][j][channel]]))#write the changed data into output data



####displaying raw image with numpy and pillow
import numpy as np
from PIL import Image
imgarry=np.array(OutputData,dtype=np.uint8)
img=Image.fromarray(imgarry)
img.show()
