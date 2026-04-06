def output_gray_raw_ppm(OutputData,Outputraw_filepath,Outputppm_filepath,OutputWid,OutputHei):

    #turn RGB raw data into ppm data for view
    # OutputWid=BackWid
    # OutputHei=BackHei
    # Outputraw_filepath="output/1-2-output_watermark_gray.raw"
    # Outputppm_filepath="output/1-2-output_watermark_gray.ppm"


    #writing the output data
    with open(Outputraw_filepath,"wb") as o:
        for i in range (OutputHei):
            for j in range (OutputWid):#go over all the pixel
                
                o.write(bytes([OutputData[i][j]]))#write the changed data into output data


    with open (Outputraw_filepath,"rb") as f: #put the output raw data into a ppm file
        OutputRaw=f.read()

    # print(f"outputraw length is {len(OutputRaw)}")
    # print(f"outputraw [0] length is {(OutputRaw[0])}")

    expected_len=OutputHei*OutputWid

    if len(OutputRaw)!=expected_len:
        print("Size don't fit. Raw length"+str(len(OutputRaw))+",Expted length"+str(expected_len))#detect the length of data
    else:
        with open (Outputppm_filepath,"w") as f:
            f.write(f"P2\n{OutputWid} {OutputHei}\n255\n")#write Gray in P2 format must be space between two data
            for i in range (0,len(OutputRaw),1):
                gray=OutputRaw[i]
                
                f.write(f"{gray} ")#must be space 
        # print(f"PPM file {Outputppm_file} is saved")





def output_color_raw_ppm(OutputData,Outputraw_filepath,Outputppm_filepath,OutputWid,OutputHei):

    ColorChannel=3
    #writing the output data to raw
    with open(Outputraw_filepath,"wb") as o:
        for i in range (OutputHei):
            for j in range (OutputWid):#go over all the pixel
                for channel in range (ColorChannel):
                    o.write(bytes([OutputData[i][j][channel]]))#write the changed data into output data




    with open (Outputraw_filepath,"rb") as f: #put the output raw data into a ppm file
        OutputRaw=f.read()

    expected_len=OutputHei*OutputWid*3
    if len(OutputRaw)!=expected_len:
        print("Size don't fit. Raw length"+str(OutputRaw)+",Expted length"+str(expected_len))#detect the length of data
    else:
        with open (Outputppm_filepath,"w") as f:
            f.write(f"P3\n{OutputWid} {OutputHei}\n255\n")#write RGB in P3 format must be space between two data
            for i in range (0,len(OutputRaw),3):
                r=OutputRaw[i]
                g=OutputRaw[i+1]
                b=OutputRaw[i+2]
                f.write(f"{r} {g} {b}\n")#must be space 
        # print(f"PPM file {Outputppm_file} is saved")


