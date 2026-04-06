def padding(input_gray_data,padding,wid,hei):
    #padding around the image
   
    #create a all 0 map with wid and hei of padding
    pad_data = [[0 for _ in range(wid + 2 * padding)] for _ in range(hei + 2 * padding)] 
    
    #put original data
    for i in range(hei):
        for j in range(wid):
            
            pad_data[i+padding][j+padding]=input_gray_data[i][j]

    # print(pad_data)
    return pad_data

    
#inner function, not for out calling
def innerconvolution(pad_data, mask, hei, wid):
    masklen = len(mask)
    pad_value = round((masklen - 1) / 2)
    con_outputdata = [[0 for _ in range(wid)] for _ in range(hei)]#create a all 0 map with wid and hei of padding

    mask_sum = sum(sum(row) for row in mask)#sum of the mask for normalization
    if mask_sum == 0:
        mask_sum = 1  #prevent division by zero

    for i in range(pad_value, hei + pad_value):#go over the padding data
        for j in range(pad_value, wid + pad_value):#go over the padding data
            consum = 0
            for m in range(masklen):#go over the mask
                for n in range(masklen):#go over the mask
                    consum += pad_data[i + m - pad_value][j + n - pad_value] * mask[m][n]
            con_outputdata[i - pad_value][j - pad_value] = int(consum / mask_sum)#calculate the convolution



    # print(con_outputdata)
    return con_outputdata

            



def convolution(input_gray_data, mask):
    
    hei=len(input_gray_data)#height of the input data
    wid=len(input_gray_data[0])#width of the input data
    padding_pixel = round((len(mask)-1)/2)
    pad_data = padding(input_gray_data, padding_pixel, wid, hei)#pad the input data
    return innerconvolution(pad_data, mask, hei, wid)


def median_filter(input_gray_data, mask_size):

    hei=len(input_gray_data)#height of the input data
    wid=len(input_gray_data[0])#width of the input data
    padding_pixel = round((mask_size-1)/2)
    pad_data = padding(input_gray_data, padding_pixel, wid, hei)#pad the input data
    output_data=[]

    for i in range(padding_pixel, hei + padding_pixel):#go over the padding data
        row=[]
        for j in range(padding_pixel, wid + padding_pixel):#go over the padding data
            mask_list=[]

            for m in range(mask_size):#go over the mask
                for n in range(mask_size):#go over the mask
                    mask_list.append(pad_data[i+m-padding_pixel][j+n-padding_pixel])
            mask_list.sort()#sorting the value around it
            median_index=(len(mask_list))//2#media index
            row.append(mask_list[median_index])
        output_data.append(row)
    return output_data  

def gaussian_kernel(mask_list,mask_size,sigma_s,sigma_r):
    center = mask_size//2
    weighted_sum = 0  
    e=2.718
    center_pixel=mask_list[center][center]
    total_weight=0


    for i in range(mask_size):
        
        for j in range(mask_size):

            spatial_distance=(i-center)**2+(j-center)**2#calculating the spatial distant of ij and center
            g_s=e**(-spatial_distance/(2*sigma_s**2))#gaussian the spital distance

            #fin the intensity difference of two
            intensity_diff=(mask_list[i][j]-center_pixel)**2
            g_r=e**(-intensity_diff/(2*sigma_r**2))


            weight=g_s*g_r
            total_weight += weight
            weighted_sum += mask_list[i][j] * weight#add up all the value after time by weight
        
        

    #normalization
    if total_weight > 0:
        return int(weighted_sum / total_weight)# and devide by the total weight
    return center_pixel 
    

            
            
            

def bilateral_filter(input_gray_data, mask_size, sigma_s, sigma_r):
    hei=len(input_gray_data)#height of the input data
    wid=len(input_gray_data[0])#width of the input data
    padding_pixel = round((mask_size-1)/2)
    pad_data = padding(input_gray_data, padding_pixel, wid, hei)#pad the input data
    output_data=[]

    for i in range(padding_pixel, hei + padding_pixel):#go over the padding data
        row=[]
        for j in range(padding_pixel, wid + padding_pixel):#go over the padding data
            mask_list=[]
            for m in range(mask_size):#go over the mask
                row_mask=[]
                for n in range(mask_size):#go over the mask
                    row_mask.append(pad_data[i+m-padding_pixel][j+n-padding_pixel])
                mask_list.append(row_mask)
            center_pixel=gaussian_kernel(mask_list,mask_size,sigma_s,sigma_r)
            row.append(center_pixel)
        output_data.append(row)
    return output_data