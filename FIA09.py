
import math

X = [[1, 2], [2, 1], [2, 3], [3, 6], [6, 5], [7, 7],[8, 6]]

def distanta(p, q):
    l=0
    for i in range(len(p)):
        l+=(p[i]-q[i])**2
    return math.sqrt(l)
print (distanta([1, 2], [3, 3]))

def initializeaza_centroizi(X, indici):
    centroizi = []
    for i in range (len(indici)):
        centroizi.append(X[indici[i]])
    
    return centroizi

print (initializeaza_centroizi(X, [0,2]))



