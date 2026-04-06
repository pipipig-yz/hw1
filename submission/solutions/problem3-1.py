from read_raw import read_gary_raw
from output_raw_ppm import output_gray_raw_ppm
from histogram import get_gray_histogram_dynamic,draw_gray_histogram_dynamic    
from noise_diff import noise_diff
from noise_fliter import convolution

ori_inputFilepath="input/rose.raw"
uni_inputFilepath="input/rose_uni.raw"
gau_inputFilepath="input/rose_gau.raw"
raw_output_dir="output/P3/P3-1/raw"
ppm_output_dir="output/P3/P3-1/ppm"

hei=256
wid=256

#read gray raw data
uni_rose_data=read_gary_raw(uni_inputFilepath,wid,hei)
gau_rose_data=read_gary_raw(gau_inputFilepath,wid,hei)
ori_rose_data=read_gary_raw(ori_inputFilepath,wid,hei)

#find the difference between original and uniform noise and plot the histogram
diff_ori_uni_data=noise_diff(ori_rose_data,uni_rose_data)
ori_uni_hist = get_gray_histogram_dynamic(diff_ori_uni_data,wid,hei)
draw_gray_histogram_dynamic(ori_uni_hist, "ori uni")


#find the difference between original and gaussian noise and plot the histogram
diff_ori_gau_data=noise_diff(ori_rose_data,gau_rose_data)
ori_gau_hist = get_gray_histogram_dynamic(diff_ori_gau_data,wid,hei)
draw_gray_histogram_dynamic(ori_gau_hist, "ori gau")



uni_noise_output_raw_path = f"{raw_output_dir}/3-1-output_uni_noise.raw"
uni_noise_output_ppm_path = f"{ppm_output_dir}/3-1-output_uni_noise.ppm"
output_gray_raw_ppm(uni_rose_data, uni_noise_output_raw_path, uni_noise_output_ppm_path, wid, hei)

gau_noise_output_raw_path = f"{raw_output_dir}/3-1-output_gau_noise.raw"
gau_noise_output_ppm_path = f"{ppm_output_dir}/3-1-output_gau_noise.ppm"
output_gray_raw_ppm(gau_rose_data, gau_noise_output_raw_path, gau_noise_output_ppm_path, wid, hei)

#apply mean noise cleaning
mask1=[[1,1,1],[1,1,1],[1,1,1]]
mask2=[[1 for _ in range(5)] for _ in range(5)]
mask3=[[1 for _ in range(7)] for _ in range(7)]



#mask1
uni_mask1_output_raw_path=f"{raw_output_dir}/3-1-output_uni_mask1.raw"
uni_mask1_output_ppm_path=f"{ppm_output_dir}/3-1-output_uni_mask1.ppm"


mask1_uni_data=convolution(uni_rose_data,mask1)
output_gray_raw_ppm(mask1_uni_data,uni_mask1_output_raw_path,uni_mask1_output_ppm_path,wid,hei)


gau_mask1_output_raw_path=f"{raw_output_dir}/3-1-output_gau_mask1.raw"
gau_mask1_output_ppm_path=f"{ppm_output_dir}/3-1-output_gau_mask1.ppm"

gau_mask1_data=convolution(gau_rose_data,mask1)
output_gray_raw_ppm(gau_mask1_data,gau_mask1_output_raw_path,gau_mask1_output_ppm_path,wid,hei)


# # 计算用mask1平滑后，与原图的差分图，并画直方图（对于均匀噪声和高斯噪声）
# diff_ori_uni_mask1 = noise_diff(ori_rose_data, mask1_uni_data)
# ori_uni_mask1_hist = get_gray_histogram_dynamic(diff_ori_uni_mask1, wid, hei)
# draw_gray_histogram_dynamic(ori_uni_mask1_hist, "ori uni mask1")

# diff_ori_gau_mask1 = noise_diff(ori_rose_data, gau_mask1_data)
# ori_gau_mask1_hist = get_gray_histogram_dynamic(diff_ori_gau_mask1, wid, hei)
# draw_gray_histogram_dynamic(ori_gau_mask1_hist, "ori gau mask1")






# Mask 2: apply convolution, save raw & ppm
uni_mask2_output_raw_path = f"{raw_output_dir}/3-1-output_uni_mask2.raw"
uni_mask2_output_ppm_path = f"{ppm_output_dir}/3-1-output_uni_mask2.ppm"

mask2_uni_data = convolution(uni_rose_data, mask2)
output_gray_raw_ppm(mask2_uni_data, uni_mask2_output_raw_path, uni_mask2_output_ppm_path, wid, hei)

gau_mask2_output_raw_path = f"{raw_output_dir}/3-1-output_gau_mask2.raw"
gau_mask2_output_ppm_path = f"{ppm_output_dir}/3-1-output_gau_mask2.ppm"

gau_mask2_data = convolution(gau_rose_data, mask2)
output_gray_raw_ppm(gau_mask2_data, gau_mask2_output_raw_path, gau_mask2_output_ppm_path, wid, hei)



# # 计算用mask2平滑后，与原图的差分图，并画直方图（对于均匀噪声和高斯噪声）
# diff_ori_uni_mask2 = noise_diff(ori_rose_data, mask2_uni_data)
# ori_uni_mask2_hist = get_gray_histogram_dynamic(diff_ori_uni_mask2, wid, hei)
# draw_gray_histogram_dynamic(ori_uni_mask2_hist, "ori uni mask2")

# diff_ori_gau_mask2 = noise_diff(ori_rose_data, gau_mask2_data)
# ori_gau_mask2_hist = get_gray_histogram_dynamic(diff_ori_gau_mask2, wid, hei)
# draw_gray_histogram_dynamic(ori_gau_mask2_hist, "ori gau mask2")



# Mask 3: apply convolution, save raw & ppm
uni_mask3_output_raw_path = f"{raw_output_dir}/3-1-output_uni_mask3.raw"
uni_mask3_output_ppm_path = f"{ppm_output_dir}/3-1-output_uni_mask3.ppm"

mask3_uni_data = convolution(uni_rose_data, mask3)
output_gray_raw_ppm(mask3_uni_data, uni_mask3_output_raw_path, uni_mask3_output_ppm_path, wid, hei)

gau_mask3_output_raw_path = f"{raw_output_dir}/3-1-output_gau_mask3.raw"
gau_mask3_output_ppm_path = f"{ppm_output_dir}/3-1-output_gau_mask3.ppm"

gau_mask3_data = convolution(gau_rose_data, mask3)
output_gray_raw_ppm(gau_mask3_data, gau_mask3_output_raw_path, gau_mask3_output_ppm_path, wid, hei)



# # 计算用mask3平滑后，与原图的差分图，并画直方图（对于均匀噪声和高斯噪声）
# diff_ori_uni_mask3 = noise_diff(ori_rose_data, mask3_uni_data)
# ori_uni_mask3_hist = get_gray_histogram_dynamic(diff_ori_uni_mask3, wid, hei)
# draw_gray_histogram_dynamic(ori_uni_mask3_hist, "ori uni mask3")

# diff_ori_gau_mask3 = noise_diff(ori_rose_data, gau_mask3_data)
# ori_gau_mask3_hist = get_gray_histogram_dynamic(diff_ori_gau_mask3, wid, hei)
# draw_gray_histogram_dynamic(ori_gau_mask3_hist, "ori gau mask3")




mask4 = [[1,1,1],[1,2,1],[1,1,1]]

#mask4
uni_mask4_output_raw_path = f"{raw_output_dir}/3-1-output_uni_mask4.raw"
uni_mask4_output_ppm_path = f"{ppm_output_dir}/3-1-output_uni_mask4.ppm"
mask4_uni_data = convolution(uni_rose_data, mask4)
output_gray_raw_ppm(mask4_uni_data, uni_mask4_output_raw_path, uni_mask4_output_ppm_path, wid, hei)

gau_mask4_output_raw_path = f"{raw_output_dir}/3-1-output_gau_mask4.raw"
gau_mask4_output_ppm_path = f"{ppm_output_dir}/3-1-output_gau_mask4.ppm"
gau_mask4_data = convolution(gau_rose_data, mask4)
output_gray_raw_ppm(gau_mask4_data, gau_mask4_output_raw_path, gau_mask4_output_ppm_path, wid, hei)





#apply gaussian noise cleaning
mask5 = [[1,2,1],[2,4,2],[1,2,1]]


#mask5
uni_mask5_output_raw_path = f"{raw_output_dir}/3-1-output_uni_mask5.raw"
uni_mask5_output_ppm_path = f"{ppm_output_dir}/3-1-output_uni_mask5.ppm"
mask5_uni_data = convolution(uni_rose_data, mask5)
output_gray_raw_ppm(mask5_uni_data, uni_mask5_output_raw_path, uni_mask5_output_ppm_path, wid, hei)

gau_mask5_output_raw_path = f"{raw_output_dir}/3-1-output_gau_mask5.raw"
gau_mask5_output_ppm_path = f"{ppm_output_dir}/3-1-output_gau_mask5.ppm"
gau_mask5_data = convolution(gau_rose_data, mask5)
output_gray_raw_ppm(gau_mask5_data, gau_mask5_output_raw_path, gau_mask5_output_ppm_path, wid, hei)

# 计算用mask5平滑后，与原图的差分图，并画直方图（对于均匀噪声和高斯噪声）
diff_ori_uni_mask5 = noise_diff(ori_rose_data, mask5_uni_data)
ori_uni_mask5_hist = get_gray_histogram_dynamic(diff_ori_uni_mask5, wid, hei)
draw_gray_histogram_dynamic(ori_uni_mask5_hist, "ori uni mask5")

diff_ori_gau_mask5 = noise_diff(ori_rose_data, gau_mask5_data)
ori_gau_mask5_hist = get_gray_histogram_dynamic(diff_ori_gau_mask5, wid, hei)
draw_gray_histogram_dynamic(ori_gau_mask5_hist, "ori gau mask5")


# mask6: 5x5 gaussian
mask6 = [
    [1,  4,  6,  4, 1],
    [4, 16, 24, 16, 4],
    [6, 24, 36, 24, 6],
    [4, 16, 24, 16, 4],
    [1,  4,  6,  4, 1]
]

uni_mask6_output_raw_path = f"{raw_output_dir}/3-1-output_uni_mask6.raw"
uni_mask6_output_ppm_path = f"{ppm_output_dir}/3-1-output_uni_mask6.ppm"
mask6_uni_data = convolution(uni_rose_data, mask6)
output_gray_raw_ppm(mask6_uni_data, uni_mask6_output_raw_path, uni_mask6_output_ppm_path, wid, hei)

gau_mask6_output_raw_path = f"{raw_output_dir}/3-1-output_gau_mask6.raw"
gau_mask6_output_ppm_path = f"{ppm_output_dir}/3-1-output_gau_mask6.ppm"
gau_mask6_data = convolution(gau_rose_data, mask6)
output_gray_raw_ppm(gau_mask6_data, gau_mask6_output_raw_path, gau_mask6_output_ppm_path, wid, hei)




# # 计算用mask6平滑后，与原图的差分图，并画直方图（对于均匀噪声和高斯噪声）
# diff_ori_uni_mask6 = noise_diff(ori_rose_data, mask6_uni_data)
# ori_uni_mask6_hist = get_gray_histogram_dynamic(diff_ori_uni_mask6, wid, hei)
# draw_gray_histogram_dynamic(ori_uni_mask6_hist, "ori uni mask6")

# diff_ori_gau_mask6 = noise_diff(ori_rose_data, gau_mask6_data)
# ori_gau_mask6_hist = get_gray_histogram_dynamic(diff_ori_gau_mask6, wid, hei)
# draw_gray_histogram_dynamic(ori_gau_mask6_hist, "ori gau mask6")




# mask7: 7x7 gaussian
mask7 = [
    [0,  0,   1,   2,   1,  0, 0],
    [0,  3,  13,  22,  13,  3, 0],
    [1, 13,  59,  97,  59, 13, 1],
    [2, 22,  97, 159,  97, 22, 2],
    [1, 13,  59,  97,  59, 13, 1],
    [0,  3,  13,  22,  13,  3, 0],
    [0,  0,   1,   2,   1,  0, 0],
]

uni_mask7_output_raw_path = f"{raw_output_dir}/3-1-output_uni_mask7.raw"
uni_mask7_output_ppm_path = f"{ppm_output_dir}/3-1-output_uni_mask7.ppm"
mask7_uni_data = convolution(uni_rose_data, mask7)
output_gray_raw_ppm(mask7_uni_data, uni_mask7_output_raw_path, uni_mask7_output_ppm_path, wid, hei)

gau_mask7_output_raw_path = f"{raw_output_dir}/3-1-output_gau_mask7.raw"
gau_mask7_output_ppm_path = f"{ppm_output_dir}/3-1-output_gau_mask7.ppm"
gau_mask7_data = convolution(gau_rose_data, mask7)
output_gray_raw_ppm(gau_mask7_data, gau_mask7_output_raw_path, gau_mask7_output_ppm_path, wid, hei)



# # 计算用mask7平滑后，与原图的差分图，并画直方图（对于均匀噪声和高斯噪声）
# diff_ori_uni_mask7 = noise_diff(ori_rose_data, mask7_uni_data)
# ori_uni_mask7_hist = get_gray_histogram_dynamic(diff_ori_uni_mask7, wid, hei)
# draw_gray_histogram_dynamic(ori_uni_mask7_hist, "ori uni mask7")

# diff_ori_gau_mask7 = noise_diff(ori_rose_data, gau_mask7_data)
# ori_gau_mask7_hist = get_gray_histogram_dynamic(diff_ori_gau_mask7, wid, hei)
# draw_gray_histogram_dynamic(ori_gau_mask7_hist, "ori gau mask7")






# #get gray histogram
# uni_gray_hist=get_gray_histogram(uni_rose_data,wid,hei)
# gau_gray_hist=get_gray_histogram(gau_rose_data,wid,hei)
# ori_gray_hist=get_gray_histogram(ori_rose_data,wid,hei)

# #draw original gray histo
# draw_gray_histogram(uni_gray_hist,"uni rose")
# draw_gray_histogram(gau_gray_hist,"gau rose")
# draw_gray_histogram(ori_gray_hist,"ori rose")