from read_raw import read_color_raw
from output_raw_ppm import output_color_raw_ppm
from histogram import get_gray_histogram_dynamic,draw_gray_histogram_dynamic    
from noise_diff import noise_diff
from noise_fliter import convolution,median_filter,bilateral_filter
from color_channel import split_color_channel,merge_color_channel


wid=256
hei=256
ori_inputFilepath="input/rose_color.raw"
ori_data=read_color_raw(ori_inputFilepath,wid,hei)
output_color_raw_ppm(ori_data, "output/P3/P3-2/raw/3-2-output_rgb_ori.raw", "output/P3/P3-2/ppm/3-2-output_rgb_ori.ppm", wid, hei)

noise_inputFilepath="input/rose_color_noise.raw"
noise_data=read_color_raw(noise_inputFilepath,wid,hei)
output_color_raw_ppm(noise_data, "output/P3/P3-2/raw/3-2-output_rgb_noise.raw", "output/P3/P3-2/ppm/3-2-output_rgb_noise.ppm", wid, hei)

r,g,b=split_color_channel(ori_data)
r_noise,g_noise,b_noise=split_color_channel(noise_data)

r_diff=noise_diff(r,r_noise)
g_diff=noise_diff(g,g_noise)
b_diff=noise_diff(b,b_noise)

r_diff_hist = get_gray_histogram_dynamic(r_diff,wid,hei)
g_diff_hist = get_gray_histogram_dynamic(g_diff,wid,hei)
b_diff_hist = get_gray_histogram_dynamic(b_diff,wid,hei)

# draw_gray_histogram_dynamic(r_diff_hist, "r_diff")
# draw_gray_histogram_dynamic(g_diff_hist, "g_diff")
# draw_gray_histogram_dynamic(b_diff_hist, "b_diff")



mask1=[[1,1,1],[1,1,1],[1,1,1]]
mask2=[[1 for _ in range(5)] for _ in range(5)]
mask3=[[1 for _ in range(7)] for _ in range(7)]
mask4 = [[1,1,1],[1,2,1],[1,1,1]]
mask5 = [[1,2,1],[2,4,2],[1,2,1]]

# mask6: 5x5 gaussian
mask6 = [
    [1,  4,  6,  4, 1],
    [4, 16, 24, 16, 4],
    [6, 24, 36, 24, 6],
    [4, 16, 24, 16, 4],
    [1,  4,  6,  4, 1]
]

mask7 = [
    [0,  0,   1,   2,   1,  0, 0],
    [0,  3,  13,  22,  13,  3, 0],
    [1, 13,  59,  97,  59, 13, 1],
    [2, 22,  97, 159,  97, 22, 2],
    [1, 13,  59,  97,  59, 13, 1],
    [0,  3,  13,  22,  13,  3, 0],
    [0,  0,   1,   2,   1,  0, 0],
]

# 对r通道用mean filter (mask1) 并且比较跟ori的差别画出historgam

# 对r_noise通道依次用mask1, mask3, mask5, mask7，以及median filter和bilateral filter，比较跟ori的差别并画直方图

# # 1. mask1 (3x3 mean filter)
# r_mask1 = convolution(r_noise, mask1)
# r_mask1_diff = noise_diff(r, r_mask1)
# r_mask1_diff_hist = get_gray_histogram_dynamic(r_mask1_diff, wid, hei)
# draw_gray_histogram_dynamic(r_mask1_diff_hist, "r_mask1_diff")

# # 2. mask3 (7x7 mean filter)
# r_mask3 = convolution(r_noise, mask3)
# r_mask3_diff = noise_diff(r, r_mask3)
# r_mask3_diff_hist = get_gray_histogram_dynamic(r_mask3_diff, wid, hei)
# draw_gray_histogram_dynamic(r_mask3_diff_hist, "r_mask3_diff")

# # 3. mask5 (3x3 Gaussian-like)
# r_mask5 = convolution(r_noise, mask5)
# r_mask5_diff = noise_diff(r, r_mask5)
# r_mask5_diff_hist = get_gray_histogram_dynamic(r_mask5_diff, wid, hei)
# draw_gray_histogram_dynamic(r_mask5_diff_hist, "r_mask5_diff")

# # 4. mask7 (7x7 Gaussian)
# r_mask7 = convolution(r_noise, mask7)
# r_mask7_diff = noise_diff(r, r_mask7)
# r_mask7_diff_hist = get_gray_histogram_dynamic(r_mask7_diff, wid, hei)
# draw_gray_histogram_dynamic(r_mask7_diff_hist, "r_mask7_diff")

# # 5. median filter
# r_median = median_filter(r_noise, 3)  # Assuming a 3x3 median filter
# r_median_diff = noise_diff(r, r_median)
# r_median_diff_hist = get_gray_histogram_dynamic(r_median_diff, wid, hei)
# draw_gray_histogram_dynamic(r_median_diff_hist, "r_median_diff")

# # 6. bilateral filter (using window size 7, sigmaColor=10, sigmaSpace=10 as commonly used)
# r_bilateral = bilateral_filter(r_noise, 7, 10, 10)
# r_bilateral_diff = noise_diff(r, r_bilateral)
# r_bilateral_diff_hist = get_gray_histogram_dynamic(r_bilateral_diff, wid, hei)
# draw_gray_histogram_dynamic(r_bilateral_diff_hist, "r_bilateral_diff")



# # 针对g通道
# # 1. mask1 (3x3 mean filter)
# g_mask1 = convolution(g_noise, mask1)
# g_mask1_diff = noise_diff(g, g_mask1)
# g_mask1_diff_hist = get_gray_histogram_dynamic(g_mask1_diff, wid, hei)
# draw_gray_histogram_dynamic(g_mask1_diff_hist, "g_mask1_diff")

# # 2. mask3 (7x7 mean filter)
# g_mask3 = convolution(g_noise, mask3)
# g_mask3_diff = noise_diff(g, g_mask3)
# g_mask3_diff_hist = get_gray_histogram_dynamic(g_mask3_diff, wid, hei)
# draw_gray_histogram_dynamic(g_mask3_diff_hist, "g_mask3_diff")

# # 3. mask5 (3x3 Gaussian-like)
# g_mask5 = convolution(g_noise, mask5)
# g_mask5_diff = noise_diff(g, g_mask5)
# g_mask5_diff_hist = get_gray_histogram_dynamic(g_mask5_diff, wid, hei)
# draw_gray_histogram_dynamic(g_mask5_diff_hist, "g_mask5_diff")

# # 4. mask7 (7x7 Gaussian)
# g_mask7 = convolution(g_noise, mask7)
# g_mask7_diff = noise_diff(g, g_mask7)
# g_mask7_diff_hist = get_gray_histogram_dynamic(g_mask7_diff, wid, hei)
# draw_gray_histogram_dynamic(g_mask7_diff_hist, "g_mask7_diff")

# # 5. median filter
# g_median = median_filter(g_noise, 3)
# g_median_diff = noise_diff(g, g_median)
# g_median_diff_hist = get_gray_histogram_dynamic(g_median_diff, wid, hei)
# draw_gray_histogram_dynamic(g_median_diff_hist, "g_median_diff")

# # 6. bilateral filter
# g_bilateral = bilateral_filter(g_noise, 7, 10, 10)
# g_bilateral_diff = noise_diff(g, g_bilateral)
# g_bilateral_diff_hist = get_gray_histogram_dynamic(g_bilateral_diff, wid, hei)
# draw_gray_histogram_dynamic(g_bilateral_diff_hist, "g_bilateral_diff")

# # 针对b通道
# # 1. mask1 (3x3 mean filter)
# b_mask1 = convolution(b_noise, mask1)
# b_mask1_diff = noise_diff(b, b_mask1)
# b_mask1_diff_hist = get_gray_histogram_dynamic(b_mask1_diff, wid, hei)
# draw_gray_histogram_dynamic(b_mask1_diff_hist, "b_mask1_diff")

# # 2. mask3 (7x7 mean filter)
# b_mask3 = convolution(b_noise, mask3)
# b_mask3_diff = noise_diff(b, b_mask3)
# b_mask3_diff_hist = get_gray_histogram_dynamic(b_mask3_diff, wid, hei)
# draw_gray_histogram_dynamic(b_mask3_diff_hist, "b_mask3_diff")

# # 3. mask5 (3x3 Gaussian-like)
# b_mask5 = convolution(b_noise, mask5)
# b_mask5_diff = noise_diff(b, b_mask5)
# b_mask5_diff_hist = get_gray_histogram_dynamic(b_mask5_diff, wid, hei)
# draw_gray_histogram_dynamic(b_mask5_diff_hist, "b_mask5_diff")

# # 4. mask7 (7x7 Gaussian)
# b_mask7 = convolution(b_noise, mask7)
# b_mask7_diff = noise_diff(b, b_mask7)
# b_mask7_diff_hist = get_gray_histogram_dynamic(b_mask7_diff, wid, hei)
# draw_gray_histogram_dynamic(b_mask7_diff_hist, "b_mask7_diff")

# # 5. median filter
# b_median = median_filter(b_noise, 3)
# b_median_diff = noise_diff(b, b_median)
# b_median_diff_hist = get_gray_histogram_dynamic(b_median_diff, wid, hei)
# draw_gray_histogram_dynamic(b_median_diff_hist, "b_median_diff")

# # 6. bilateral filter
# b_bilateral = bilateral_filter(b_noise, 7, 10, 10)
# b_bilateral_diff = noise_diff(b, b_bilateral)
# b_bilateral_diff_hist = get_gray_histogram_dynamic(b_bilateral_diff, wid, hei)
# draw_gray_histogram_dynamic(b_bilateral_diff_hist, "b_bilateral_diff")


# 合成新图像：r用median，g用median，b用mask3
r_new = median_filter(r_noise, 3)
g_new = median_filter(g_noise, 3)
b_new = convolution(b_noise, mask3)

# 融合三个通道生成图片数据
rgb_new = []
for i in range(hei):
    row = []
    for j in range(wid):
        row.append([r_new[i][j], g_new[i][j], b_new[i][j]])
    rgb_new.append(row)

# 写raw和ppm
rgb_output_raw_path = "output/P3/P3-2/raw/3-2-output_rgb_median_median_m3.raw"
rgb_output_ppm_path = "output/P3/P3-2/ppm/3-2-output_rgb_median_median_m3.ppm"

output_color_raw_ppm(rgb_new, rgb_output_raw_path, rgb_output_ppm_path, wid, hei)

# # r/g/b通道都用bilateral filter
# r_bilateral = bilateral_filter(r_noise, 7, 10, 10)
# g_bilateral = bilateral_filter(g_noise, 7, 10, 10)
# b_bilateral = bilateral_filter(b_noise, 7, 10, 10)

# # 融合三个通道生成图片数据
# rgb_bilateral = []
# for i in range(hei):
#     row = []
#     for j in range(wid):
#         row.append([r_bilateral[i][j], g_bilateral[i][j], b_bilateral[i][j]])
#     rgb_bilateral.append(row)

# # 写raw和ppm
# rgb_bilateral_raw_path = "output/P3/P3-2/raw/3-2-output_rgb_bilateral_bilateral_bilateral.raw"
# rgb_bilateral_ppm_path = "output/P3/P3-2/ppm/3-2-output_rgb_bilateral_bilateral_bilateral.ppm"

# output_color_raw_ppm(rgb_bilateral, rgb_bilateral_raw_path, rgb_bilateral_ppm_path, wid, hei)

# r通道用mean g和b用gaussian试一下


# # r 先用median filter (3x3)，再用mean filter (3x3)
# r_rmed = median_filter(r_noise, 3)
# r_new2 = convolution(r_rmed, mask1)

# # g 先用median filter (3x3)，再用mean filter (3x3)
# g_gmed = median_filter(g_noise, 3)
# g_new2 = convolution(g_gmed, mask1)

# # b 直接用mean filter (3x3)
# b_new2 = convolution(b_noise, mask1)

# # 合成新图像
# rgb_new2 = []
# for i in range(hei):
#     row = []
#     for j in range(wid):
#         row.append([r_new2[i][j], g_new2[i][j], b_new2[i][j]])
#     rgb_new2.append(row)

# # 写raw和ppm
# rgb_output_raw_path_2 = "output/P3/P3-2/raw/3-2-output_rgb_rmedmean_gmedmean_bmean.raw"
# rgb_output_ppm_path_2 = "output/P3/P3-2/ppm/3-2-output_rgb_rmedmean_gmedmean_bmean.ppm"

# output_color_raw_ppm(rgb_new2, rgb_output_raw_path_2, rgb_output_ppm_path_2, wid, hei)

# # r 通道用 mean filter (3x3)
# r_rmean = convolution(r_noise, mask1)

# # g 通道用 median filter (3x3) 再 mean filter (3x3)
# g_gmed = median_filter(g_noise, 3)
# g_gmedmean = convolution(g_gmed, mask1)

# # b 通道用 median filter (3x3) 再 mean filter (3x3)
# b_bmed = median_filter(b_noise, 3)
# b_bmedmean = convolution(b_bmed, mask1)

# # 合成新图像
# rgb_new3 = []
# for i in range(hei):
#     row = []
#     for j in range(wid):
#         row.append([r_rmean[i][j], g_gmedmean[i][j], b_bmedmean[i][j]])
#     rgb_new3.append(row)

# # 写raw和ppm
# rgb_output_raw_path_3 = "output/P3/P3-2/raw/3-2-output_rgb_mean_medmean_medmean.raw"
# rgb_output_ppm_path_3 = "output/P3/P3-2/ppm/3-2-output_rgb_mean_medmean_medmean.ppm"

# output_color_raw_ppm(rgb_new3, rgb_output_raw_path_3, rgb_output_ppm_path_3, wid, hei)

# --- R: median filter (3x3)
r_median = median_filter(r_noise, 3)

# --- G: gaussian (7x7) + median(3x3)
g_gau = convolution(g_noise, mask7)
g_gau_median = median_filter(g_gau, 3)

# --- B: gaussian (7x7) + mean(7x7)
b_gau = convolution(b_noise, mask7)
b_gau_mean = convolution(b_gau, mask3)

# --- Merge channels
rgb_final = []
for i in range(hei):
    row = []
    for j in range(wid):
        row.append([r_median[i][j], g_gau_median[i][j], b_gau_mean[i][j]])
    rgb_final.append(row)

# --- Write output
rgb_output_raw_path = "output/P3/P3-2/raw/3-2-output_rgb_median_median_m3.raw"
rgb_output_ppm_path = "output/P3/P3-2/ppm/3-2-output_rgb_median_median_m3.ppm"
output_color_raw_ppm(rgb_final, rgb_output_raw_path, rgb_output_ppm_path, wid, hei)