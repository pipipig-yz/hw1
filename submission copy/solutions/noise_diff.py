from histogram import get_gray_histogram,draw_gray_histogram
def noise_diff(ori_data,noise_data):

    hei=len(ori_data)
    wid=len(ori_data[0])
    diff_data=[]
    for i in range(hei):
        row=[]
        for j in range(wid):
            row.append(noise_data[i][j]-ori_data[i][j])
        diff_data.append(row)
    
    return diff_data