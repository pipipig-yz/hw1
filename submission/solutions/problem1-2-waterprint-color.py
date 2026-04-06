
from output_raw_ppm import output_color_raw_ppm
BackWid=256#image widthe and length can be changed if it is not a square photo
BackHei=256
ColorChannel=3# reserved for grayscale or more channel

LogoWid=128
LogoHei=128


#load the Backrgound image binray read the raw file 
with open("input/building2_color.raw","br") as f:
    raw=f.read()

index=0
BackData=[]#creating a three channel table for data with wid and len
for i in range(BackHei):
    row=[]
    for j in range(BackWid):
        pixel=[]
        for chanels in range(ColorChannel):
    
            pixel.append(raw[index])#put RGB value in to each pixel
            index+=1
        row.append(pixel)
    BackData.append(row)



#load the Logo image binray read the raw file 
with open("input/dku_logo_color.raw","br") as f:
    raw=f.read()

index=0
LogoData=[]#creating a three channel table for data with wid and len
for i in range(LogoHei):
    row=[]
    for j in range(LogoWid):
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
for i in range(BackWid):
    row=[]
    for j in range(BackHei):
        pixel=[]
        
        if startY<i<endY and startX<j<endX:#when the pixel reach the range of center logo, can't be equal or logoX will exceed
            logoX=j-startX#be careful with the end point, logoX range from 0 to 127 
            logoY=i-startY

            if 54<logoX<74 and 54<logoY<74:
                for channel in range (ColorChannel):
                    pixel.append(LogoData[logoY][logoX][channel])

            elif LogoData[logoY][logoX][0]>whiterate and LogoData[logoY][logoX][1]>whiterate and LogoData[logoY][logoX][2]>whiterate: #if RGB all bigger than 253 then is it is white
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





#turn RGB raw data into ppm data for view
OutputWid=BackWid
OutputHei=BackHei
Outputraw_file="output/P1/P1-2/1-2-output_watermark_color.raw"
Outputppm_file="output/P1/P1-2/1-2-output_watermark_color.ppm"


# output_color_raw_ppm(OutputData,Outputraw_file,Outputppm_file,OutputWid,OutputHei)

#writing the output data
with open("output/P1/P1-2/1-2-output_watermark_color.raw","wb") as o:
    for i in range (BackHei):
        for j in range (BackWid):#go over all the pixel
            for channel in range (ColorChannel):
                o.write(bytes([OutputData[i][j][channel]]))#write the changed data into output data





with open (Outputraw_file,"rb") as f: #put the output raw data into a ppm file
    OutputRaw=f.read()

expected_len=OutputHei*OutputWid*3
if len(OutputRaw)!=expected_len:
    print("Size don't fit. Raw length"+str(OutputRaw)+",Expted length"+str(expected_len))#detect the length of data
else:
    with open (Outputppm_file,"w") as f:
        f.write(f"P3\n{OutputWid} {OutputHei}\n255\n")#write RGB in P3 format must be space between two data
        for i in range (0,len(OutputRaw),3):
            r=OutputRaw[i]
            g=OutputRaw[i+1]
            b=OutputRaw[i+2]
            f.write(f"{r} {g} {b}\n")#must be space 
    # print(f"PPM file {Outputppm_file} is saved")

