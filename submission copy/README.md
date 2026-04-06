# CS207 Homework Assignment #1
# March 2026
# Name: Yucheng Zhu
# NetID: yz997
# Email: yz997@duke.edu
# OS: macOS 13.5
# Python version: 3.9.16
# Submission data: Mar29


## Dependencies
matplotlib (used for plotting image histograms)
pip install matplotlib

## how to run?
python solutions/problem1-1.py

## input
input: all the input image is in the foler of input

## output
output: all the out put image raw and ppm is in the foler of output
for example: for problem1-2, the output image path is output/P1/P1-2/1-2-output_watermark_color.ppm

# Problem 1
## Problem 1-1
Run:python solutions/problem1-1.py
Input: input/building2_color.raw
Output:output/P1/P1-1/1-1-output_building2_gray.raw, 1-1-output_building2_gray.ppm

## Problem 1-2 color
Run:python solutions/problem1-2-waterprint-color.py
Input:input/building2_color.raw,input/dku_logo_color.raw
Output: output/P1/P1-2/1-2-output_watermark_color.raw

## Problem 1-2 gray
Run:python solutions/problem1-2-waterprint-gray.py
Input: input/building2_color.raw,input/dku_logo_gray.raw
Output:output/P1/P1-2/1-2-output_watermark_gray.raw, 1-2-output_watermark_gray.ppm

## Problem 1-3 
Run:python solutions/problem1-3.py
Input: input/F-16.raw
Output: output/P1/P1-3/1-3-output_F-16_negative.raw

# Problem 2
## Problem 2-1 (Histogram / Linear Scaling / Histogram Equalization)
Run:python solutions/problem2-1.py

Input (grayscale raw, 256x256):
- input/rose_bright.raw
- input/rose_mid.raw
- input/rose_dark.raw (should be provided with the homework input set)

Output:
- Original images: output/P2/original/
  - 2-bright.raw, 2-bright.ppm
  - 2-mid.raw, 2-mid.ppm
  - 2-dark.raw, 2-dark.ppm
- Linear scaling results: output/P2/linear_scale/
  - 2-bright_ls.raw, 2-bright_ls.ppm
  - 2-mid_ls.raw, 2-mid_ls.ppm
  - 2-dark_ls.raw, 2-dark_ls.ppm
- Histogram equalization results: output/P2/histogram_equalization/
  - 2-bright_he.raw, 2-bright_he.ppm
  - 2-mid_he.raw, 2-mid_he.ppm
  - 2-dark_he.raw, 2-dark_he.ppm

Notes:
- The script also plots histograms using Matplotlib.

## functions

read_color_raw(path,imageWid,imageLen)
read raw file and out put for color data[wid][hei] = [R, G, B] or for gray data[wid][hei]=grayscale

output_gray_raw_ppm(OutputData,Outputraw_filepath,Outputppm_filepath,OutputWid,OutputHei):
read OutputData data[row][col] = [R, G, B] and raw_filepath and ppm_filepath. Outputing the raw and ppm file in the according file path. 

draw_color_histogram(image_data, width, height)
read: image data (both color and gray) and show the histrogram using Matplotlib

grayscale(RGBdata,BackWid,BackHei):
read the RGB data and output the gray data

# Problem 3
## Problem 3-1 (Linear Noise Cleaning)
Run: python solutions/problem3-1.py

Input:
- input/rose.raw (original grayscale image, 256x256)
- input/rose_uni.raw (uniform noise image)
- input/rose_gau.raw (gaussian noise image)

Output:
- Original noise images: output/P3/P3-1/raw/, output/P3/P3-1/ppm/
  - 3-1-output_uni_noise.raw / .ppm
  - 3-1-output_gau_noise.raw / .ppm
- Mean filter results (3x3, 5x5, 7x7): output/P3/P3-1/raw/, output/P3/P3-1/ppm/
  - 3-1-output_uni_mask1.raw / gau_mask1.raw (3x3 mean)
  - 3-1-output_uni_mask2.raw / gau_mask2.raw (5x5 mean)
  - 3-1-output_uni_mask3.raw / gau_mask3.raw (7x7 mean)
- Weighted mean filter (3x3): output/P3/P3-1/raw/, output/P3/P3-1/ppm/
  - 3-1-output_uni_mask4.raw / gau_mask4.raw
- Gaussian filter results (3x3, 5x5, 7x7): output/P3/P3-1/raw/, output/P3/P3-1/ppm/
  - 3-1-output_uni_mask5.raw / gau_mask5.raw (3x3 gaussian)
  - 3-1-output_uni_mask6.raw / gau_mask6.raw (5x5 gaussian)
  - 3-1-output_uni_mask7.raw / gau_mask7.raw (7x7 gaussian)

Notes:
- The script also plots noise difference histograms using Matplotlib to compare filter performance.

## Problem 3-2 (Color Image Noise Cleaning)
Run: python solutions/problem3-2.py

Input:
- input/rose_color.raw (original color image, 256x256 RGB)
- input/rose_color_noise.raw (noisy color image)


Output:
The color image after using R: median, G median, B 7x7 mean
rgb_output_raw_path = "output/P3/P3-2/raw/3-2-output_rgb_median_median_m3.raw"
rgb_output_ppm_path = "output/P3/P3-2/ppm/3-2-output_rgb_median_median_m3.ppm"


Notes:
- Color image processing applies filters independently to R, G, B channels then combines.