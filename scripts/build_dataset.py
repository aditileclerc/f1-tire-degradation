"""Build and cache the dataset for one or more seasons."""
import argparse

from f1deg.data.load import load_season


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--season", type=int, required=True)
    p.add_argument("--out", default="data/raw")
    args = p.parse_args()
    df = load_season(args.season)
    path = f"{args.out}/laps_{args.season}.parquet"
    df.to_parquet(path)
    print(f"wrote {len(df):,} laps -> {path}")


if __name__ == "__main__":
    main()
