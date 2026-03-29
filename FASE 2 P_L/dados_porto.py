import matplotlib.pyplot as plt
from datetime import datetime

# --- Função para carregado o arquivo ---
def carregar_dados(caminho):
    dicionario = {}
    try:
        with open(caminho, "r") as arquivo:
            next(arquivo)  # Pula o cabeçalho
            for linha in arquivo:
                separa = linha.strip().split(",")
                if len(separa) < 8: continue
                
                data_str = separa[0]
                # Salva como tupla: (precip, tmax, tmin, insol, tmed, umi, vento)
                valores = tuple(float(x) for x in separa[1:])
                dicionario[data_str] = valores
        return dicionario
    except FileNotFoundError:
        print("Erro: Arquivo não encontrado.")
        return {}

# --- Função para mais chuvoso! ---
def calcular_mes_mais_chuvoso(todos_os_dados):
    chuvas_mensais = {}
    for data_str, valores in todos_os_dados.items():
        mes_ano = data_str[3:] 
        precipitacao = valores[0]
        chuvas_mensais[mes_ano] = chuvas_mensais.get(mes_ano, 0) + precipitacao
    pior_mes = max(chuvas_mensais, key=chuvas_mensais.get)
    maior_valor = chuvas_mensais[pior_mes]
    return pior_mes, maior_valor

# --- Media de temperatura função ---
def calcular_medias_anuais_tmin(todos_os_dados, mes_alvo):
    medias_anuais = {}
    for ano in range(2006, 2017):
        soma_tmin = 0
        contagem = 0
        for data_str, valores in todos_os_dados.items():
            dt = datetime.strptime(data_str, "%d/%m/%Y")
            if dt.month == mes_alvo and dt.year == ano:
                soma_tmin += valores[2] 
                contagem += 1
        
        if contagem > 0:
            chave = f"{mes_alvo}/{ano}"
            medias_anuais[chave] = soma_tmin / contagem
    return medias_anuais

# PROGRAMA PRINCIPAL===============================================

caminho_csv = "arquivo_fase2/info.csv"
dados = carregar_dados(caminho_csv)

if not dados:
    print("Falha ao carregar dados. Encerrando.")
else:
    # --- ITEM A ========================
    while True:
        try:
            ini_str = input("Início (MM/AAAA): ").strip().replace(" ", "/")
            fim_str = input("Fim (MM/AAAA): ").strip().replace(" ", "/")
            dt_ini = datetime.strptime(ini_str, "%m/%Y")
            dt_fim = datetime.strptime(fim_str, "%m/%Y")
            if dt_ini > dt_fim:
                print("Data inicial deve ser menor que a final!")
                continue
            break
        except ValueError:
            print("Formato inválido! Use MM/AAAA.")

    print("\n1-Todos | 2-Precipitação | 3-Temperatura | 4-Umidade/Vento")
    opcao = input("Escolha sua opção: ")

    print(f"\n{'DATA':<12} | DADOS DO PERÍODO")
    print("-" * 50)
    for d_str, val in dados.items():
        dt_atual = datetime.strptime(d_str, "%d/%m/%Y")
        if dt_ini <= dt_atual <= dt_fim:
            # val = (precip, tmax, tmin, insol, tmed, umi, vento)
            if opcao == '1': print(f"{d_str:<12} | {val}")
            elif opcao == '2': print(f"{d_str:<12} | Chuva: {val[0]}mm")
            elif opcao == '3': print(f"{d_str:<12} | Máx: {val[1]}°C / Mín: {val[2]}°C")
            elif opcao == '4': print(f"{d_str:<12} | Umi: {val[5]}% / Vento: {val[6]}km/h")

    # --- ITEM B: MÊS MAIS CHUVOSO ---
    mes_chuvoso, total_chuva = calcular_mes_mais_chuvoso(dados)
    print(f"\n--- ITEM B ---\nO mês mais chuvoso de todo o arquivo foi {mes_chuvoso} com {total_chuva:.2f}mm.")

    # --- ITEM C, D e E: MÉDIA DAS MÍNIMAS (2006-2016) ---
    print("\n--- ITENS C, D, E: ANÁLISE 2006-2016 ---")
    while True:
        try:
            mes_escolhido = int(input("Informe o mês para média das mínimas (1-12): "))
            if 1 <= mes_escolhido <= 12: break
        except: pass
        print("Mês inválido!")

    # Executa a função do Item C
    dic_medias = calcular_medias_anuais_tmin(dados, mes_escolhido)

    if dic_medias:
        # Item E: Média Geral do Dicionário do Item C
        media_geral = sum(dic_medias.values()) / len(dic_medias)
        print(f"\nMédia geral da temperatura mínima para o mês {mes_escolhido} (11 anos): {media_geral:.2f}°C")

        # Item D: Gráfico de Barras
        plt.figure(figsize=(12, 6))
        plt.bar(dic_medias.keys(), dic_medias.values(), color="blue")
        plt.title(f"Médias de Temperatura Mínima - Mês {mes_escolhido} (2006-2016)")
        plt.xlabel("Ano")
        plt.ylabel("Temperatura Mínima Média (°C)")
        plt.tight_layout()
        plt.show()
    else:
        print("Não foram encontrados dados para esse mês no período 2006-2016.")