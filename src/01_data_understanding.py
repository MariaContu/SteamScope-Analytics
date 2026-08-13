import pandas as pd


DATA_PATH = "data/raw/steam_top_games_2026.csv"


def main():
    df = pd.read_csv(DATA_PATH)

    print("\n=== DIMENSÕES ===")
    print(df.shape)

    print("\n=== COLUNAS ===")
    print(df.columns.tolist())

    print("\n=== PRIMEIROS REGISTROS ===")
    print(df.head())

    print("\n=== INFORMAÇÕES ===")
    df.info()

    print("\n=== VALORES AUSENTES ===")
    print(df.isna().sum())

    print("\n=== DUPLICATAS ===")
    print(f"Linhas duplicadas: {df.duplicated().sum()}")
    print(f"App IDs duplicados: {df['app_id'].duplicated().sum()}")

    print("\n=== ESTATÍSTICAS ===")
    print(df.describe())


if __name__ == "__main__":
    main()