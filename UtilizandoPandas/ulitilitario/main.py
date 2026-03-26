import pandas as pd
from datetime import datetime

def abrir_csv(caminho):
    df = pd.read_csv(caminho)
    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df = df.set_index("data").sort_index()
    return df


def valid_data(df,dataini,datafim):
    filtro = df.loc[dataini:datafim].copy()
    filtro = filtro.reset_index()
    filtro['data'] = filtro['data'].dt.strftime('%d/%m/%Y')
    return filtro

def s_i (df,tabg,tabt,tabp,tabumv,):

    tabumv['um_relativa'] = df['um_relativa'].map(lambda x: f"{x}%")
    tabumv['vel_vento'] = df['vel_vento'].map(lambda x: f"{x} m/s")
    tabp["precip"] = df['precip'].map(lambda x: f'{x}%')
    tabt["maxima"] = df['maxima'].map(lambda x: f'{x}°C')
    tabt["minima"] = df['minima'].map(lambda x: f'{x}°C')
    tabt["temo_media"] = df['temo_media'].map(lambda x: f'{x}°C')
    tabg['um_relativa'] = df['um_relativa'].map(lambda x: f"{x}%")
    tabg['vel_vento'] = df['vel_vento'].map(lambda x: f"{x} m/s")
    tabg["precip"] = df['precip'].map(lambda x: f'{x}%')
    tabg["maxima"] = df['maxima'].map(lambda x: f'{x}°C')
    tabg["minima"] = df['minima'].map(lambda x: f'{x}°C')
    tabg["temp_media"] = df['temp_media'].map(lambda x: f'{x}°C')
    tabg["horas_insol"] = df['horas_insol'].map(lambda x: f'{x}h')

    return tabg,tabt,tabp,tabumv










