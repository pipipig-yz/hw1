

BackWid=256#image widthe and length can be changed if it is not a square photo
BackHei=256
ColorChannel=3# reserved for grayscale or more channel

LogoWid=128
LogoHei=128


#load the Backrgound image binray read the raw file 
with open("Project1_Files/Images/building2_color.raw","br") as f:
    raw=f.read()

index=0
BackData=[]#creating a three channel table for data with wid and len
for i in range(BackWid):
    row=[]
    for j in range(BackHei):
        pixel=[]
        for chanels in range(ColorChannel):
    
            pixel.append(raw[index])#put RGB value in to each pixel
            index+=1
        row.append(pixel)
    BackData.append(row)



#load the Logo image binray read the raw file 
with open("Project1_Files/Images/dku_logo_color.raw","br") as f:
    raw=f.read()

index=0
LogoData=[]#creating a three channel table for data with wid and len
for i in range(LogoWid):
    row=[]
    for j in range(LogoHei):
        pixel=[]
        for chanels in range(ColorChannel):
            
            pixel.append(raw[index])#put RGB value in to each pixel
            index+=1
        row.append(pixel)
    LogoData.append(row)


#creating and watermarking the logo

#locate the top right pixel location to find center
startX=int((BackWid-LogoWid)/2)
startY=int((BackHei-LogoHei)/2)

#find the end point of logo in background
endX=BackWid-startX
endY=BackHei-startY



whiterate=235 #if RGB all bigger than 235 than it is a white pixel
OutputData=[]
for i in range(BackHei):
    row=[]
    for j in range(BackWid):
        pixel=[]
        
        if startY<i<endY and startX<j<endX:#when the pixel reach the range of center logo, can't be equal or logoX will exceed
            logoX=j-startX#be careful with the end point, logoX range from 0 to 127 
            logoY=i-startY

            if LogoData[logoY][logoX][0]>whiterate and LogoData[logoY][logoX][1]>whiterate and LogoData[logoY][logoX][2]>whiterate: #if RGB all bigger than 253 then is it is white
                for channel in range (ColorChannel):#use the background pixel
                    pixel.append(BackData[i][j][channel])

            else:#it is not a white pixel--show the logo
                for channel in range (ColorChannel):
                    pixel.append(LogoData[logoY][logoX][channel])

        #for pixel not in the range of logo          
        else:
            for channel in range (ColorChannel):
                    pixel.append(BackData[i][j][channel])     
        row.append(pixel)
    OutputData.append(row)




#writing the output data
with open("output/output_watermark_color.raw","wb") as o:
    for i in range (BackHei):
        for j in range (BackWid):#go over all the pixel
            for channel in range (ColorChannel):
                o.write(bytes([OutputData[i][j][channel]]))#write the changed data into output data




####displaying raw image with numpy and pillow
import numpy as np
from PIL import Image
imgarry=np.array(OutputData,dtype=np.uint8)
img=Image.fromarray(imgarry)
img.show()
#possible way to not use library 