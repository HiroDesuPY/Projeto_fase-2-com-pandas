from ulitilitario import main as m
import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt

def consertadata(datai,dataf):
     

    datai = datetime.strptime(datai, "%m/%Y")
    dataf = datetime.strptime(dataf, "%m/%Y")
    return datai,dataf

def printando():
    print ("-"*30 + "\n")
    print ("| 1. Para ver todos os dados.            |\n")
    print ("| 2. Para ver a Pecipitação.             |\n")
    print ("| 3. Para ver a Temperatura.             |\n")
    print ("| 4. Para ver a Umidade e vel. de vento. |\n")
    print ("-" * 30)



    


tabela = m.abrir_csv("UtilizandoPandas/info/info.csv")

while True:

    print ("=" * 30 + "\n")
    dataini = input('Digite a data inicial (mm/yyyy): ').strip().replace(" ","/")
    datafim = input('Digite a data final (mm/yyyy): ').strip().replace(" ","/")
    print ("=" * 30 + "\n")
    datainivali, datafimvali = consertadata(dataini,datafim)
    
    try:
        if datainivali > datafimvali:

            print("A data inicial deve ser menor ou igual à data final.")
            raise ValueError
        
        else:
            break
        
    except ValueError as e:
        print(f"Formato de data inválido. Use o formato mm/yyyy.{e}")
        continue

       
        

print (printando())
tabelafiltro = m.valid_data(tabela,datainivali,datafimvali)
tabelageral = tabelafiltro.copy()
tabelaprecip = tabelafiltro[["data","precip"]].copy()
tabelatemp = tabelafiltro[["data","maxima","minima","temp_media"]].copy()
tabelaumi_vel = tabelafiltro[['data','um_relativa','vel_vento']].copy()

while True:
    try:
        opcao = int(input("Digite a opção desejada:  "))
        if opcao > 4 or opcao < 1:
            print("Opção invalida!")
            raise ValueError
        
        else:
            break
        
    except ValueError as e:
        print(f"Opção invalida! {e}")
        continue

tabelag, tabelat, tabelap, tabelaumiv = m.s_i(tabelafiltro,tabelageral,tabelatemp,tabelaprecip,tabelaumi_vel)


if opcao == 1: print (tabelag)
elif opcao == 2: print (tabelap)
elif opcao == 3: print (tabelaumiv)
elif opcao == 4: print (tabelaumiv)
else: print("Opção inválida.")








