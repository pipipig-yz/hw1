from read_raw import read_color_raw

imageWid=256
imageLen=256
ColorChannel=3

# #binray read the raw file 
# with open("Project1_Files/Images/building2_color.raw","br") as f:
#     raw=f.read()

# index=0
# InputData=[]#creating a three channel table for data with wid and len
# for i in range(imageWid):
#     row=[]
#     for j in range(imageLen):
#         pixel=[]
#         for chanels in range(ColorChannel):
    
#             pixel.append(raw[index])#put RGB value in to each pixel
#             index+=1
#         row.append(pixel)
#     InputData.append(row)

InputPath="input/building2_color.raw"
InputData=read_color_raw(InputPath,imageWid,imageLen)

#creating a output data while putting gray pixel into it
OutputData=[]
for i in range(imageLen):
    row=[]
    for j in range(imageWid):
        pixel=int(InputData[i][j][0]*0.299+InputData[i][j][1]*0.587+InputData[i][j][2]*0.114)
        
        row.append(pixel)
    OutputData.append(row)

#write the output data into a raw file
with open("output/P1/P1-1/1-1-output_building2_gray.raw","bw") as f:
    for i in range(imageLen):
        for j in range(imageWid):
            f.write(bytes([OutputData[i][j]]))


#turn gray raw data into ppm data for view
OutputWid=imageWid
OutputHei=imageLen
Outputraw_file="output/P1/P1-1/1-1-output_building2_gray.raw"
Outputppm_file="output/P1/P1-1/1-1-output_building2_gray.ppm"

with open (Outputraw_file,"rb") as f: #put the output raw data into a ppm file
    OutputRaw=f.read()

expected_len=OutputHei*OutputWid
if len(OutputRaw)!=expected_len:
    print("Size don't fit. Raw length"+str(OutputRaw)+",Expted length"+str(expected_len))#detect the length of data
else:
    with open (Outputppm_file,"w") as f:
        f.write(f"P2\n{OutputWid} {OutputHei}\n255\n")#write Gray in P2 format must be space between two data
        for i in range (0,len(OutputRaw),1):
            gray=OutputRaw[i]
            
            f.write(f"{gray} ")#must be space 
    # print(f"PPM file {Outputppm_file} is saved")