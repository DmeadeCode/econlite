import pandas as pd


# load the file and return a dataframe
def load_file(filepath):
    # this might break if the file is weird
    try:
        df = pd.read_csv(filepath)
        return df
    except:
        print("Error: couldn't load file " + filepath)
        return None
