import cv2 as cv
import numpy as np

def sign(x):
    if(not x):
       return 0
    else:
        return x/abs(x)
image = cv.imread(r'robo1.png') 
gray = cv.cvtColor(cv.resize(image, (int(image.shape[0] * 0.75), int(image.shape[1] * 0.75)), interpolation = cv.INTER_CUBIC), cv.COLOR_BGR2GRAY)
aruco_dict = cv.aruco.getPredefinedDictionary(cv.aruco.DICT_ARUCO_ORIGINAL)
parameters = cv.aruco.DetectorParameters()
detector = cv.aruco.ArucoDetector(aruco_dict, parameters)
corners, ids, rejected = detector.detectMarkers(gray)
print("Detected markers:", ids)
posl = {}
for a in range(0,len(corners)):
    posl[ids[a][0]] = [int((corners[a][0][0][1] + corners[a][0][1][1] + corners[a][0][2][1] + corners[a][0][3][1])/4), int((corners[a][0][0][0] + corners[a][0][1][0] + corners[a][0][2][0] + corners[a][0][3][0])/4)]
print(posl)       

keys = list(posl.keys())
keys.sort()
posl = {i: posl[i] for i in keys}
print(posl)

pathL = ['S']
rdir = []
for a in posl:
    if(a+1 in posl):
        n = np.array(posl[a]) - np.array(posl[a+1])
        rdir += [[sign(n[0]),sign(n[1])]]

clock = [[[-1,0],[0,1]],[[0,1],[1,0]],[[1,0], [0,-1]],[[0,-1],[-1,0]]]
antiClock = [[[-1,0],[0,-1]],[[0,-1],[1,0]],[[1,0], [0,1]],[[0,1],[-1,0]]]
print(rdir)
for a in range(0,len(rdir)-1):
    if([rdir[a], rdir[a+1]] in clock):
        pathL += ['R']
    elif([rdir[a], rdir[a+1]] in antiClock):
        pathL += ['L']
    else:
        print([rdir[a], rdir[a+1]])
        pathL += ['ERROR']
pathL += ['E']
print(pathL)