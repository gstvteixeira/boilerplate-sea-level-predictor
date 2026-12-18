import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Lê os dados
    df = pd.read_csv("epa-sea-level.csv")

    # Figura e gráfico de dispersão (scatter)
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Primeira reta: todos os dados, indo até 2050
    res1 = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    anos1 = range(df["Year"].min(), 2051)
    ax.plot(anos1, [res1.intercept + res1.slope * x for x in anos1], "r")

    # Segunda reta: só de 2000 em diante, indo até 2050
    df_recent = df[df["Year"] >= 2000]
    res2 = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])
    anos2 = range(2000, 2051)
    ax.plot(anos2, [res2.intercept + res2.slope * x for x in anos2], "green")

    # Título e rótulos exatamente como no enunciado
    ax.set_title("Rise in Sea Level")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")

    # Mantenha as duas linhas finais originais do template
    # (o savefig e o return dele, normalmente return plt.gca())
    plt.savefig("sea_level_plot.png")
    return plt.gca()