from histogram import get_gray_histogram
def histogram_equalization_gray(input_data,width,height):

    input_hist=get_gray_histogram(input_data,width,height)

    #cdf
    cdf=[0]*256
    running=0
    for i in range (256):
        running+=input_hist[i]
        cdf[i]=running
    
    #min of cdf
    min_cdf=None
    for i in range (256):
        if cdf[i]!=0:
            min_cdf=cdf[i]
            break
        
    total = width * height
    if min_cdf is None or total == min_cdf:
            return 


    
    #creating a new i and old i map based on cdf
    #lut index is old i, lut[i] value is the new i
    lut=[0]*256
    for i in range (256):
        new_i=int(round((cdf[i]-min_cdf)*255/(total-min_cdf)))
        new_i = max(0, min(255, new_i))
        lut[i]=new_i

    OutputData=[]
    for i in range (height):
        row=[]
        for j in range (width):

            oldi=input_data[i][j]
            newi=lut[oldi]
            

            row.append(newi)
        OutputData.append(row)


    return OutputData