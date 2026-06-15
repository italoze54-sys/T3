def imprimir(mat):
    for f in mat:
        print(f)
    print()

def validar(lab,visitado, f, c):
    
    filas = len(lab)
    columnas = len(lab[0])
    
    if f < 0 or f >= filas:
        return False

    if c < 0 or c >= columnas:
        return False

    if lab[f][c] == 0:
        return False

    if visitado[f][c]:
        return False
    
    return True


def laberinto(lab, res, visitado, f, c, vidas ):
    
    if f == 0 and c == 0:
        res[f][c] = 1
        imprimir(res)
        return True

    if validar(lab, visitado, f, c):
        
        vidasRaton = vidas
        
        if lab[f][c] == -1: #El ratonsito pierda 1 corazon
            vidasRaton -= 1
            
        elif lab[f][c] == -2:#El ratonsito pierda 2 corazones
            vidasRaton -= 2
            
        if vidasRaton <= 0:
            return False

        visitado[f][c] = True
        res[f][c] = 1

        print("El ratonsito le quedan: :", vidasRaton," de vida")
        imprimir(res)
        
        if laberinto(lab, res, visitado, f + 1, c, vidasRaton):#abajo
            return True

        if laberinto(lab, res, visitado, f, c + 1, vidasRaton): #derecha
            return True

        if laberinto(lab, res, visitado, f - 1, c, vidasRaton): #arriba
            return True

        if laberinto(lab, res, visitado, f, c - 1, vidasRaton):#izquierda
            return True
        
        visitado[f][c] = False
        res[f][c] = 0
        return False

    return False


lab = [
    [1,1,1,1,0,1,1,1,1],
    [-2,0,0,-1,0,1,0,1,0],
    [1,1,0,1,1,1,0,1,0],  
    [0,1,0,-1,0,0,0,-1,0],
    [1,1,1,1,1,1,1,1,0],
    [-1,0,0,0,0,0,0,1,1],
    [1,1,1,1,-1,1,1,1,0],
    [1,0,0,1,0,1,0,1,0],
    [1,1,-1,1,1,1,0,1,1]
]

filas = len(lab)
columnas = len(lab[0])

res = [[0 for _ in range(columnas)] for _ in range(filas)]
visitado = [[False for _ in range(columnas)] for _ in range(filas)]

if laberinto(lab, res, visitado, 8, 0, 3):
    print("PUDIMOS ESCAPAR!!!")
    imprimir(res)
else:
    print("NO HAY SALIDA...!!!")