import argparse
import data_loader


parser = argparse.ArgumentParser(description="EconLite - simple data analysis tool")
parser.add_argument("--file", help="path to the data file")
args = parser.parse_args()

if args.file:
    df = data_loader.load_file(args.file)
    if df is not None:
        print(df.head())
else:
    print("No file specified. Use --file to load a CSV.")
