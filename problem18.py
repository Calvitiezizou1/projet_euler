T1 = [75]
T2 = [95, 64]
T3 = [17, 47, 82]
T4 = [18, 35, 87, 10]
T5 = [20 , 4, 82, 47, 65]
T6 = [19, 1, 23, 75, 3, 34]
T7 = [88, 2 ,77 ,73 ,7 ,63 ,67]
T8 = [99, 65, 4, 28, 6, 16, 70, 92]
T9 = [41 ,41 ,26 ,56 ,83 ,40 ,80 ,70 ,33]
T10= [41, 48, 72, 33, 47, 32, 37, 16, 94,29]
T11= [53 ,71 ,44 ,65 ,25, 43 ,91 ,52 ,97 ,51 ,14]
T12= [70, 11 ,33, 28, 77, 73, 17, 78, 39, 68, 17, 57]
T13= [91 ,71 ,52 ,38 ,17 ,14 ,91 ,43 ,58, 50 ,27 ,29, 48]
T14= [63 ,66, 4, 68, 89, 53, 67 ,30, 73 ,16 ,69 ,87 ,40 ,31]
T15= [4 ,62 ,98 ,27 ,23 ,9 ,70 ,98 ,73 ,93 ,38 ,53 ,60 ,4 ,23]
import numpy as np

PYRAMIDE= [T1,T2,T3,T4,T5,T6,T7,T8,T9,T10,T11,T12,T13,T14,T15]


def longestPath():
    triangle = PYRAMIDE
    for row in range(len(triangle)-2 , -1 , -1):
        for col in range(len(triangle[row])):
            triangle[row][col] += max(triangle[row+1][col],triangle[row+1][col+1])
            print(triangle[row][col])
    return triangle[0][0]

print(longestPath())