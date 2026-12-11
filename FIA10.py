import math

date = {
    "D01": {"venit": 3.2, "vechime": 4.5, "datorii": 6.1, "rambursat": 0},
    "D02": {"venit": 6.5, "vechime": 5.4, "datorii": 2.6, "rambursat": 1},
    "D03": {"venit": 8.1, "vechime": 3.9, "datorii": 6.9, "rambursat": 0},
    "D04": {"venit": 8.0, "vechime": 6.1, "datorii": 6.4, "rambursat": 1},
    "D05": {"venit": 2.6, "vechime": 9.5, "datorii": 2.1, "rambursat": 1},
    "D06": {"venit": 8.5, "vechime": 4.2, "datorii": 0.5, "rambursat": 1},
    "D07": {"venit": 2.4, "vechime": 9.4, "datorii": 5.6, "rambursat": 0},
    "D08": {"venit": 7.0, "vechime": 4.8, "datorii": 6.2, "rambursat": 0},
    "D09": {"venit": 5.5, "vechime": 1.3, "datorii": 2.9, "rambursat": 0},
    "D10": {"venit": 2.6, "vechime": 0.9, "datorii": 0.0, "rambursat": 1},
    "D11": {"venit": 6.9, "vechime": 8.4, "datorii": 4.6, "rambursat": 1},
    "D12": {"venit": 4.9, "vechime": 9.3, "datorii": 7.6, "rambursat": 0},
    "D13": {"venit": 2.1, "vechime": 7.5, "datorii": 1.1, "rambursat": 1},
    "D14": {"venit": 6.1, "vechime": 0.7, "datorii": 4.7, "rambursat": 0},
    "D15": {"venit": 8.9, "vechime": 7.8, "datorii": 3.8, "rambursat": 1},
    "D16": {"venit": 8.1, "vechime": 5.5, "datorii": 6.4, "rambursat": 0},
    "D17": {"venit": 3.1, "vechime": 4.8, "datorii": 4.1, "rambursat": 0},
    "D18": {"venit": 9.0, "vechime": 0.3, "datorii": 1.5, "rambursat": 1},
    "D19": {"venit": 6.0, "vechime": 9.2, "datorii": 6.5, "rambursat": 1},
    "D20": {"venit": 7.3, "vechime": 0.7, "datorii": 7.2, "rambursat": 0},
    "D21": {"venit": 2.1, "vechime": 7.4, "datorii": 2.6, "rambursat": 1},
    "D22": {"venit": 7.0, "vechime": 3.8, "datorii": 7.2, "rambursat": 0},
    "D23": {"venit": 2.9, "vechime": 5.0, "datorii": 3.1, "rambursat": 0},
    "D24": {"venit": 6.5, "vechime": 6.2, "datorii": 4.2, "rambursat": 1},
}
ATRIBUTE = ["venit", "vechime", "datorii"]
nou = [6.0, 4.0, 3.0]
#1
print(len(date))
print(date["D01"])
print(date["D01"]["venit"])
#2
def vector(dosar):
    lista = []
    for atribut in ATRIBUTE:
        lista.append(dosar[atribut])
    return lista

print(vector(date["D01"]))
#3
def imparte_date(date, n_test):
    chei = list(date.keys())
    n_total = len(chei)
    n_antrenare = n_total - n_test
    antrenare = {}
    test = {}
    for i in range(len(chei)):
        if i < n_antrenare:
            antrenare[chei[i]] =date[chei[i]]
        else:
            test[chei[i]] = date[chei[i]]
    return antrenare, test
antrenare , test = imparte_date(date, 6)
print (len(antrenare), len(test))
print(list(test.keys()))
#4
def distanta(p, q):
    d = 0
    for i in range (len(p)):
        d+= (p[i]-q[i])**2
    return math.sqrt(d)
print(round(distanta(nou, vector(date["D06"])), 2))
#5
def media(puncte):
    m=[]
    for i in range(len(puncte[0])):
        m.append(0)
    for j in range(len(puncte[0])):
        for i in range(len(puncte)):
            m[j]+=puncte[i][j]
        m[j] = m[j]/len(puncte)
    return m
print(media([[1, 2, 3], [3, 4, 5]]))
#6
def antreneaza_centroizi(antrenare):
    lista_0 = []
    lista_1 = []
    for obj in antrenare.values():
        if obj["rambursat"] == 1:
            lista_1.append(vector(obj))
        else:
            lista_0.append(vector(obj))
    centroizi = {}
    centroizi[0] = media(lista_0)
    centroizi[1] = media(lista_1)
    return centroizi
centroizi = antreneaza_centroizi(antrenare)
print([round(v, 2) for v in centroizi[1]])
print([round(v, 2) for v in centroizi[0]])
#7
def prezice_centroid(x, centroizi):
    d_0 = distanta(x, centroizi[0])
    d_1 = distanta(x, centroizi[1])
    if d_0 < d_1:
        return 0
    return 1
print(prezice_centroid(nou, centroizi))





