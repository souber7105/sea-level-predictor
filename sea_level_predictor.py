import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():

    # 1. Importar el conjunto de datos
    df = pd.read_csv('epa-sea-level.csv')

    # 2. Seleccionar las variables
    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']

    # 3. Crear el grafico de dispersion
    plt.figure(figsize=(12, 6))

    plt.scatter(
        x,
        y,
        color='blue',
        label='Historical Data'
    )

    # 4. Primera regresion lineal
    # Utilizar todos los datos historicos
    regression_all = linregress(x, y)

    # Generar los anios desde 1880 hasta 2050
    years_all = range(1880, 2051)

    # Calcular los valores proyectados
    sea_level_all = [
        regression_all.slope * year
        + regression_all.intercept
        for year in years_all
    ]

    # Dibujar la primera recta
    plt.plot(
        years_all,
        sea_level_all,
        color='red',
        label='Trend 1880-2050'
    )

    # 5. Segunda regresion lineal
    # Filtrar los datos desde el anio 2000
    df_recent = df.loc[df['Year'] >= 2000]

    # Seleccionar las variables
    x_recent = df_recent['Year']
    y_recent = df_recent['CSIRO Adjusted Sea Level']

    # Calcular la segunda regresion
    regression_recent = linregress(
        x_recent,
        y_recent
    )

    # Generar los anios desde 2000 hasta 2050
    years_recent = range(2000, 2051)

    # Calcular los valores proyectados
    sea_level_recent = [
        regression_recent.slope * year
        + regression_recent.intercept
        for year in years_recent
    ]

    # Dibujar la segunda recta
    plt.plot(
        years_recent,
        sea_level_recent,
        color='green',
        label='Trend 2000-2050'
    )

    # 6. Configurar etiquetas y titulo
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    # Configurar las marcas del eje horizontal
    plt.xticks(range(1850, 2076, 25))

    # Agregar la leyenda
    plt.legend()

    # Ajustar la distribucion del grafico
    plt.tight_layout()

    # 7. Guardar y devolver el grafico
    # No modificar las siguientes dos lineas
    plt.savefig('sea_level_plot.png')
    return plt.gca()
