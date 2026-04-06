from read_raw import read_color_raw,read_gary_raw
from grayscale import grayscale
from output_raw_ppm import output_gray_raw_ppm

BackWid=256#image widthe and length can be changed if it is not a square photo
BackHei=256
ColorChannel=3# reserved for grayscale or more channel

LogoWid=128
LogoHei=128


# #load the Backrgound image binray read the raw file 
# with open("Project1_Files/Images/building2_color.raw","br") as f:
#     raw=f.read()

# index=0
# BackData=[]#creating a three channel table for data with wid and len
# for i in range(BackWid):
#     row=[]
#     for j in range(BackHei):
#         pixel=[]
#         for chanels in range(ColorChannel):
    
#             pixel.append(raw[index])#put RGB value in to each pixel
#             index+=1
#         row.append(pixel)
#     BackData.append(row)

BackData=read_color_raw("input/building2_color.raw",BackWid,BackHei)

# GrayBackData=[]#receive the color data and use problem 1-1 to turn it into gray data
# for i in range(BackWid):
#     row=[]
#     for j in range(BackHei):
#         pixel=int(BackData[i][j][0]*0.299+BackData[i][j][1]*0.587+BackData[i][j][2]*0.114)
        
#         row.append(pixel)
#     GrayBackData.append(row)

GrayBackData=grayscale(BackData,BackWid,BackHei)



# ###############
# # load the gray Logo image binray read the raw file 
# with open("Project1_Files/Images/dku_logo_gray.raw","br") as f:
#     LogoRaw=f.read()

# index=0
# LogoData=[]#creating a gray table for data with wid and len
# for i in range(LogoWid):
#     row=[]
#     for j in range(LogoHei):
#         row.append(LogoRaw[index])#put Gray value in to each pixel
#         index+=1
        
#     LogoData.append(row)

#use funtion to read gray raw data
LogoData=read_gary_raw("input/dku_logo_gray.raw",LogoHei,LogoWid)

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
        
        
        if startY<i<endY and startX<j<endX:#when the pixel reach the range of center logo, can't be equal or logoX will exceed
            logoX=j-startX#be careful with the end point, logoX range from 0 to 127 
            logoY=i-startY

            if 54<logoX<74 and 34<logoY<74:
                row.append(LogoData[logoY][logoX])

            elif LogoData[logoY][logoX]>whiterate: #if gray all bigger than 253 then is it is white
                
                row.append(GrayBackData[i][j])

            else:#it is not a white pixel--show the logo
                
                row.append(LogoData[logoY][logoX])

        #for pixel not in the range of logo          
        else:
            
            row.append(GrayBackData[i][j])     
        
    OutputData.append(row)



#turn RGB raw data into ppm data for view
OutputWid=BackWid
OutputHei=BackHei
Outputraw_filepath="output/P1/P1-2/1-2-output_watermark_gray.raw"
Outputppm_filepath="output/P1/P1-2/1-2-output_watermark_gray.ppm"

output_gray_raw_ppm(OutputData,Outputraw_filepath,Outputppm_filepath,OutputWid,OutputHei)

# #writing the output data
# with open("output/1-2-output_watermark_gray.raw","wb") as o:
#     for i in range (BackHei):
#         for j in range (BackWid):#go over all the pixel
            
#             o.write(bytes([OutputData[i][j]]))#write the changed data into output data






# with open (Outputraw_filepath,"rb") as f: #put the output raw data into a ppm file
#     OutputRaw=f.read()

# # print(f"outputraw length is {len(OutputRaw)}")
# # print(f"outputraw [0] length is {(OutputRaw[0])}")

# expected_len=OutputHei*OutputWid

# if len(OutputRaw)!=expected_len:
#     print("Size don't fit. Raw length"+str(len(OutputRaw))+",Expted length"+str(expected_len))#detect the length of data
# else:
#     with open (Outputppm_filepath,"w") as f:
#         f.write(f"P2\n{OutputWid} {OutputHei}\n255\n")#write Gray in P2 format must be space between two data
#         for i in range (0,len(OutputRaw),1):
#             gray=OutputRaw[i]
            
#             f.write(f"{gray} ")#must be space 
#     # print(f"PPM file {Outputppm_file} is saved")

