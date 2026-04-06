from histogram import get_gray_histogram

def linear_scaling_gray(input_data,wid,hei):##应该先计算scale的幅度 然后调整每一个像素值

    input_hist_data=get_gray_histogram(input_data,wid,hei)


    #find min and max

    min_hist = None
    max_hist = None

    for i in range(len(input_hist_data)):
        if input_hist_data[i]!=0:
            min_hist=i
            break
    for i in range (len(input_hist_data)-1,-1,-1):
        if input_hist_data[i]!=0:
            max_hist=i
            break

   

    if min_hist is None or max_hist is None or max_hist == min_hist:
        return input_data[:]

    newilist=[0]*256
    for i in range(256):
        if input_hist_data[i]==0:#if there is no pixel is this grayscale
            continue
        new_i = int(round((i - min_hist) * 255 / (max_hist - min_hist)))#using the linear scaling formula, but round up 
        new_i = max(0, min(255, new_i))#make sure the grayscale is in 0-255
        newilist[i]=new_i

    OutputData=[]

    for i in range (hei):
        row=[]
        for j in range (wid):

            oldi=input_data[i][j]
            newi=newilist[oldi]#the index is old i and the value is the new i
            

            row.append(newi)
        OutputData.append(row)

            
    

    return OutputData