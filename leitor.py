import serial
from math import atan2,sqrt,cos,sin

def main():
    ser=abrir_porta()
    while True:
        valores=lendo_portas(ser)
        print(matematica_foda(valores))

def abrir_porta():
    #esse vai ser o meu objeto Serial que tera as informaçoes do prompt do arduino
    ser=serial.Serial(
        port='COM4',
        baudrate=115200,
        timeout=1
    )
    print(f"Porta aberta: {ser.is_open}")

    return ser

def lendo_portas(ser):
    while True:
        #Retorna a linha da porta seria
        line=ser.readline()
        line=line.decode('utf-8').strip()
        dados=line.split(",")
        valores=[]
        for i in dados:
            try:
                if i!=0:
                    valores.append(float(i))
                else:
                    valores.append(0.00)
            except ValueError:
                if i:
                    valores.append(True)
                else:
                    valores.append(False)
        if len(valores)==10:
            break
    return valores
    """
    Ok, so para especificar, o 0 é o tempo em ms, o 1, 2 e 3 sao os dados do
    acelerometro em x, y e z, respectivamente
    4,5 e 6 sao os dados do giroscopios em rot x,y e z respectivamente
    7,8,9 sao os dados do magnetometro em x,y e z respectivamente
    10 é o true/false do botao
    """

def matematica_foda(valores):
    #vamos fazer a aceleraçao total
    atotal=[valores[0],valores[1],valores[2]]

    Rotx=atan2(atotal[1],atotal[2])
    Roty=atan2(-atotal[0], sqrt((atotal[1])**2 + (atotal[2])**2))

    #rotaçao em z
    mtotal=[valores[3],valores[4],valores[5]]

    mxtrans = mtotal[0]*cos(Roty)+mtotal[2]*sin(Roty)
    mytrans = mtotal[0]*sin(Rotx)*sin(Roty)+mtotal[1]*cos(Rotx)-mtotal[2]*sin(Rotx)*cos(Roty)

    Rotz=atan2(-mytrans,mxtrans)

    resultado={
        "x" :Rotx,
        "y" :Roty,
        "z" :Rotz,
        "botao" :valores[len(valores)-1]
    }
    return resultado

if __name__=='__main__':
    main()

 