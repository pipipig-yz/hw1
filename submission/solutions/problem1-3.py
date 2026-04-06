#questions: numpy use? file photo path#can't open raw file, library of numpy and pil? environment?requirement?

from histogram import draw_color_histogram,get_color_histogram


ImageWidth=512#image widthe and length can be changed if it is not a square photo
ImageHeight=512
ColorChannel=3# reserved for grayscale or more channel



InputData=[]#load photo in to RGB channels
for i in range (ImageHeight):
    row=[]
    for j in range (ImageWidth):
        pixel=[]
        for channel in range (ColorChannel):
            pixel.append(0)#frist set the RGB value to 0
        row.append(pixel)
    InputData.append(row)

with open("input/F-16.raw","rb") as f: #import photo as binary read binary photo path?????when submit
    raw=f.read()#raw is the binay of photo

index=0 #the pointer when reading the photo
for i in range (ImageHeight):
    for j in range (ImageWidth):#go over all the pixel
        for channel in range (ColorChannel):
            InputData[i][j][channel]=raw[index] #load the rgb value in the inputimage
            index+=1

OutputData=[]#creat output photo 
for i in range (ImageHeight):
    row=[]
    for j in range (ImageWidth):
        pixel=[]
        for channel in range (ColorChannel):
            pixel.append(0)#frist set the RGB value to 0
        row.append(pixel)
    OutputData.append(row)






#here is the algorithm of changing the image negative 
index=0 #the pointer when reading the photo
for i in range (ImageHeight):
    for j in range (ImageWidth):#go over all the pixel
        for channel in range (ColorChannel):
            OutputData[i][j][channel]=255-InputData[i][j][channel]
            index+=1


#output raw image
with open("output/P1/P1-3/1-3-output_F-16_negative.raw","wb") as o:
    for i in range (ImageHeight):
        for j in range (ImageWidth):#go over all the pixel
            for channel in range (ColorChannel):
                o.write(bytes([OutputData[i][j][channel]]))#write the changed data into output data




#turn RGB raw data into ppm data for view
OutputWid=ImageWidth
OutputHei=ImageHeight
Outputraw_file="output/P1/P1-3/1-3-output_F-16_negative.raw"
Outputppm_file="output/P1/P1-3/1-3-output_F-16_negative.ppm"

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



#histogram
rgb_hist=get_color_histogram(InputData,ImageWidth,ImageHeight)
draw_color_histogram(rgb_hist,"F-16 Original")

rgb_histN=get_color_histogram(OutputData,ImageWidth,ImageHeight)
draw_color_histogram(rgb_histN,"F-16 Nagetive")


