def grayscale(RGBdata,BackWid,BackHei):
    GrayData=[]#receive the color data and use problem 1-1 to turn it into gray data
    for i in range(BackWid):
        row=[]
        for j in range(BackHei):
            pixel=int(RGBdata[i][j][0]*0.299+RGBdata[i][j][1]*0.587+RGBdata[i][j][2]*0.114)
            
            row.append(pixel)
        GrayData.append(row)
    return GrayData