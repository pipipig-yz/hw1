import matplotlib.pyplot as plt
def get_color_histogram(image_data, width, height):
    r_hist=[0]*256#set a 0 list to sort all RGB value
    g_hist=[0]*256
    b_hist=[0]*256

    for i in range (width):
        for j in range (height):
            r_hist[image_data[i][j][0]]+=1# for 3 color channnel, add one for each channel's bright
            g_hist[image_data[i][j][1]]+=1
            b_hist[image_data[i][j][2]]+=1
    #now we got RGB 3 list, with each brightness is accumulated

    return [r_hist,g_hist,b_hist]

def get_gray_histogram(image_data, width, height):
    g_hist=[0]*256#collecting gray histogram vale
    for i in range (height):
        for j in range (width):
            g_hist[image_data[i][j]]+=1
            
    return g_hist

def draw_color_histogram(rgb_hist,name):

    #plot
    plt.figure(figsize=(10, 5))
    plt.plot(rgb_hist[0], color='red', label='Red Channel')
    plt.plot(rgb_hist[1], color='green', label='Green Channel')
    plt.plot(rgb_hist[2], color='blue', label='Blue Channel')
    plt.title('RGB Histogram of '+name)
    plt.xlabel('Pixel Value (0-255)')
    plt.ylabel('Count')
    plt.xlim([0, 255])
    plt.legend()
    plt.show()

def draw_gray_histogram(g_hist,name):
    
    plt.figure(figsize=(10, 5))
    plt.plot(g_hist,color='black',label='Gray Channel')
    plt.legend()
    plt.title("Gray Histogram of "+name)
    plt.xlabel('Pixel value 0-255')
    plt.xlim([0,255])
    plt.ylabel('count')
    plt.show()


def get_gray_histogram_dynamic(image_data, width, height):
    """Generate histogram for noise difference values, range -255 to 255."""
    # Fixed range for noise diff: -255 to 255 (total 511 bins, index 0 = -255, index 255 = 0)
    OFFSET = 255  # offset to shift -255..255 to 0..510
    g_hist = [0] * 511  # indices 0 to 510 represent -255 to +255

    for i in range(height):
        for j in range(width):
            val = image_data[i][j]
            idx = val + OFFSET
            # Clip to valid range just in case
            if 0 <= idx < 511:
                g_hist[idx] += 1

    return g_hist

def draw_gray_histogram_dynamic(g_hist, name):
    

    x_values = list(range(-255, 256))  # -255 to 255
    total_pixels = sum(g_hist)
    # Compute mean
    if total_pixels > 0:
        mean_acc = 0
        for i in range(511):
            mean_acc += x_values[i] * g_hist[i]
        mean = mean_acc / total_pixels

        # Compute standard deviation
        var_acc = 0
        for i in range(511):
            var_acc += ((x_values[i] - mean) ** 2) * g_hist[i]
        std = (var_acc / total_pixels) ** 0.5
    else:
        mean = 0
        std = 0

    # Plot histogram
    plt.figure(figsize=(10, 5))
    plt.plot(x_values, g_hist, color='black', label='Gray Channel')
    plt.axvline(mean, color='red', linestyle='--', label='Mean={:.2f}'.format(mean))
    plt.axvline(mean + std, color='blue', linestyle='--', label='Std+ ({:.2f})'.format(std))
    plt.axvline(mean - std, color='blue', linestyle='--', label='Std- ({:.2f})'.format(std))
    plt.title("Gray Histogram of {}\nMean={:.2f}, Std={:.2f}".format(name, mean, std))
    plt.xlabel('Pixel / Noise value (-255 to 255)')
    plt.ylabel('Count')
    plt.xlim([-255, 255])
    plt.legend()
    plt.show()
    # plt.legend()
    # plt.title("Gray Histogram of " + name)
    # plt.xlabel('Pixel / Noise value (-255 to 255)')
    # plt.ylabel('Count')
    # plt.xlim([-255, 255])
    # plt.show()





# #testing for color
# ImageWidth=512#image widthe and length can be changed if it is not a square photo
# ImageHeight=512
# ColorChannel=3# reserved for grayscale or more channel

# with open("Project1_Files/Images/F-16.raw","rb") as f: #import photo as binary read binary photo path?????when submit
#     raw=f.read()#raw is the binay of photo

# InputData=[]#load photo in to RGB channels
# for i in range (ImageHeight):
#     row=[]
#     for j in range (ImageWidth):
#         pixel=[]
#         for channel in range (ColorChannel):
#             pixel.append(0)#frist set the RGB value to 0
#         row.append(pixel)
#     InputData.append(row)



# index=0 #the pointer when reading the photo
# for i in range (ImageHeight):
#     for j in range (ImageWidth):#go over all the pixel
#         for channel in range (ColorChannel):
#             InputData[i][j][channel]=raw[index] #load the rgb value in the inputimage
#             index+=1

# # draw_color_histogram(InputData, ImageWidth, ImageHeight)

# #test for gray

# LogoWid=128
# LogoHei=128
# #load the gray Logo image binray read the raw file 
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

# # draw_gray_histogram(LogoData, LogoWid, LogoHei)