from UtilizandoPandas.ulitilitario import funções as m
import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt

def consertadata(data_str):
    try:
        return datetime.strptime(data_str.strip().replace(" ", "/"), "%m/%Y")
    except ValueError:
        return None



def printando():
    print ("-"*30 + "\n")
    print ("| 1. Para ver todos os dados.            |\n")
    print ("| 2. Para ver a Pecipitação.             |\n")
    print ("| 3. Para ver a Temperatura.             |\n")
    print ("| 4. Para ver a Umidade e vel. de vento. |\n")
    print ("-" * 30)

def mes_maischuva(df):
    tabela_maischuva =  df.loc[df['precip'].idxmax()]
    print (f"data mais chuvos: {tabela_maischuva['data']}")
    print (f"Precipitação: {tabela_maischuva['precip']}%")
    

tabela = m.abrir_csv("UtilizandoPandas/info/info.csv")

while True:

    print ("=" * 30 + "\n")
    dataini = input('Digite a data inicial (mm/yyyy): ').strip().replace(" ","/")
    datafim = input('Digite a data final (mm/yyyy): ').strip().replace(" ","/")
    print ("=" * 30 + "\n")
    datainivali = consertadata(dataini)
    datafimvali = consertadata(datafim)

    
    try:
        if datainivali and datafimvali:
            if datainivali <= datafimvali:
                break
        else:
            print ("A data inicial deve ser menor ou igual! ")
            raise ValueError
    except ValueError as e:
        print (f"Data invalida: {e}")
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
tabelamaischuvoso = mes_maischuva(tabelafiltro)

if opcao == 1: print (tabelag)
elif opcao == 2: print (tabelap)
elif opcao == 3: print (tabelaumiv)
elif opcao == 4: print (tabelaumiv)
else: print("Opção inválida.")

mes_maischuva(tabelafiltro)


#tabela 2006 ---------- 2016 -------
try:
    tabela2006_2016 = m.valid_data(tabela, datetime(2006, 1, 1), datetime(2016, 12, 31))
    tabela2006_2016 = tabela2006_2016.reset_index()


except Exception as e:
    print(f"Erro ao filtrar dados: {e}")


while True:
    try:
        mes_usu = int(input("Digite o número do mês para ver a média de temperatura minima (1-12): "))
        if mes_usu < 1 or mes_usu > 12:
            print("Número do mês inválido! Digite um número entre 1 e 12.")
            raise ValueError
        else:
            break
    except ValueError as e:
        print(f"Entrada inválida! {e}")
        continue


tabela2006_2016['data'] = pd.to_datetime(tabela2006_2016['data'], format="%d/%m/%Y")

tab2006_2016filtro = tabela2006_2016[tabela2006_2016['data'].dt.month == mes_usu]

media_minima = tab2006_2016filtro['minima'].mean()

tab2006_2016filtro = tab2006_2016filtro[['data', 'minima']].copy()
print (f"resultado da pesquisa: {tab2006_2016filtro.shape[0]}")
print (f"A média da temperatura minima: {media_minima:.2f}°C")
print ("Media geral da temperatura minima: {:.2f}°C".format(tabela2006_2016['minima'].mean()))

media_por_ano = tabela2006_2016.groupby(tabela2006_2016['data'].dt.year)['minima'].mean()

plt.figure(figsize=(8, 4))
plt.bar(media_por_ano.index, media_por_ano.values, color='blue')
plt.xlabel('Data')
plt.ylabel('Temperatura Mínima (°C)')
plt.title(f"Médias de Temperatura Mínima - Mês {mes_usu} (2006-2016)")
plt.tight_layout()
plt.show()
