#!/usr/bin/env python3
from histogram import get_gray_histogram,draw_gray_histogram
from read_raw import read_gary_raw
from linear_scaling import linear_scaling_gray
from histogram_Equalization import histogram_equalization_gray
from output_raw_ppm import output_gray_raw_ppm

#stating the file path
bright_rose_path="input/rose_bright.raw"
mid_rose_path="input/rose_mid.raw"
dark_rose_path="input/rose_dark.raw"

Hei=256
Wid=256

#read gray raw data
bright_rose_data=read_gary_raw(bright_rose_path,Wid,Hei)
mid_rose_data=read_gary_raw(mid_rose_path,Wid,Hei)
dark_rose_data=read_gary_raw(dark_rose_path,Wid,Hei)


#get gray histogram
bright_gray_hist=get_gray_histogram(bright_rose_data,Wid,Hei)
mid_gray_hist=get_gray_histogram(mid_rose_data,Wid,Hei)
dark_gray_hist=get_gray_histogram(dark_rose_data,Wid,Hei)

#draw original gray histo
draw_gray_histogram(bright_gray_hist,"bright rose")
draw_gray_histogram(mid_gray_hist,"mid rose")
draw_gray_histogram(dark_gray_hist,"dark rose")

#output original gray raw and ppm
bright_raw_path = "output/P2/original/2-bright.raw"
bright_ppm_path = "output/P2/original/2-bright.ppm" 
mid_raw_path = "output/P2/original/2-mid.raw"
mid_ppm_path = "output/P2/original/2-mid.ppm"
dark_raw_path = "output/P2/original/2-dark.raw"
dark_ppm_path = "output/P2/original/2-dark.ppm"
output_gray_raw_ppm(bright_rose_data, bright_raw_path, bright_ppm_path, Wid, Hei)
output_gray_raw_ppm(mid_rose_data, mid_raw_path, mid_ppm_path, Wid, Hei)
output_gray_raw_ppm(dark_rose_data, dark_raw_path, dark_ppm_path, Wid, Hei)


#####################

#apply linera scaling

# bright
bright_ls_raw_path = "output/P2/linear_scale/2-bright_ls.raw"
bright_ls_ppm_path = "output/P2/linear_scale/2-bright_ls.ppm"
bright_ls_data = linear_scaling_gray(bright_rose_data, Wid, Hei)
output_gray_raw_ppm(bright_ls_data, bright_ls_raw_path, bright_ls_ppm_path, Wid, Hei)
bright_ls_hist=get_gray_histogram(bright_ls_data,Wid,Hei)
draw_gray_histogram(bright_ls_hist,"bright ls")

# mid
mid_ls_raw_path = "output/P2/linear_scale/2-mid_ls.raw"
mid_ls_ppm_path = "output/P2/linear_scale/2-mid_ls.ppm"
mid_ls_data = linear_scaling_gray(mid_rose_data, Wid, Hei)
output_gray_raw_ppm(mid_ls_data, mid_ls_raw_path, mid_ls_ppm_path, Wid, Hei)
mid_ls_hist=get_gray_histogram(mid_ls_data,Wid,Hei)
draw_gray_histogram(mid_ls_hist,"mid ls")

# dark
dark_ls_raw_path = "output/P2/linear_scale/2-dark_ls.raw"
dark_ls_ppm_path = "output/P2/linear_scale/2-dark_ls.ppm"
dark_ls_data = linear_scaling_gray(dark_rose_data, Wid, Hei)
output_gray_raw_ppm(dark_ls_data, dark_ls_raw_path, dark_ls_ppm_path, Wid, Hei)
dark_ls_hist=get_gray_histogram(dark_ls_data,Wid,Hei)
draw_gray_histogram(dark_ls_hist,"dark ls")





# #histogram equalization
# bright
bright_he_raw_path = "output/P2/histogram_equalization/2-bright_he.raw"
bright_he_ppm_path = "output/P2/histogram_equalization/2-bright_he.ppm"
bright_he_data = histogram_equalization_gray(bright_rose_data, Wid, Hei)
output_gray_raw_ppm(bright_he_data, bright_he_raw_path, bright_he_ppm_path, Wid, Hei)
bright_he_hist=get_gray_histogram(bright_he_data,Wid,Hei)
draw_gray_histogram(bright_he_hist,"bright he")

# mid
mid_he_raw_path = "output/P2/histogram_equalization/2-mid_he.raw"
mid_he_ppm_path = "output/P2/histogram_equalization/2-mid_he.ppm"
mid_he_data = histogram_equalization_gray(mid_rose_data, Wid, Hei)
output_gray_raw_ppm(mid_he_data, mid_he_raw_path, mid_he_ppm_path, Wid, Hei)
mid_he_hist=get_gray_histogram(mid_he_data,Wid,Hei)
draw_gray_histogram(mid_he_hist,"mid he")

# dark
dark_he_raw_path = "output/P2/histogram_equalization/2-dark_he.raw"
dark_he_ppm_path = "output/P2/histogram_equalization/2-dark_he.ppm"
dark_he_data = histogram_equalization_gray(dark_rose_data, Wid, Hei)
output_gray_raw_ppm(dark_he_data, dark_he_raw_path, dark_he_ppm_path, Wid, Hei)
dark_he_hist=get_gray_histogram(dark_he_data,Wid,Hei)
draw_gray_histogram(dark_he_hist,"dark he")

