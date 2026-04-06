def read_color_raw(path,imageWid,imageLen):

    
    ColorChannel=3

    #binray read the raw file 
    with open(path,"br") as f:
        raw=f.read()

    index=0
    InputData=[]#creating a three channel table for data with wid and len
    for i in range(imageLen):
        row=[]
        for j in range(imageWid):
            pixel=[]
            for chanels in range(ColorChannel):
        
                pixel.append(raw[index])#put RGB value in to each pixel
                index+=1
            row.append(pixel)
        InputData.append(row)
    
    return InputData

def read_gary_raw(path,imageWid,imageLen):

    with open(path,"br") as f:
        LogoRaw=f.read()

    index=0
    LogoData=[]#creating a gray table for data with wid and len
    for i in range(imageLen):
        row=[]
        for j in range(imageWid):
            row.append(LogoRaw[index])#put Gray value in to each pixel
            index+=1
            
        LogoData.append(row)

    return LogoData

