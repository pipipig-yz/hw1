def split_color_channel(color_data):
    r=[]
    g=[]
    b=[]
    for i in range(len(color_data)):
        r_row=[]
        g_row=[]
        b_row=[]
        for j in range(len(color_data[0])):
            r_row.append(color_data[i][j][0])
            g_row.append(color_data[i][j][1])
            b_row.append(color_data[i][j][2])
        r.append(r_row)
        g.append(g_row)
        b.append(b_row)

    return r,g,b

def merge_color_channel(r,g,b):
    color_data=[]
    for i in range(len(r)):
        row=[]
        for j in range(len(r[0])):
            row.append([r[i][j],g[i][j],b[i][j]])
        color_data.append(row)
    return color_data