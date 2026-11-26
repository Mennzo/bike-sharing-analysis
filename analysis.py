from pathlib import Path
import pandas as pd

# Read and prepare the dataset
def load_data():
    df = pd.read_csv(Path(__file__).parent / 'data' / 'hour.csv')
    df = df.drop_duplicates()
    df['dteday'] = pd.to_datetime(df['dteday'])
    df['Year'] = df['yr'].map({0: 2011, 1: 2012})
    # Season labels follow the supplied UCI description.
    df['Season'] = df['season'].map({1: 'Winter', 2: 'Spring', 3: 'Summer', 4: 'Fall'})
    df['Weather'] = df['weathersit'].map({1: 'Clear', 2: 'Mist / Cloudy', 3: 'Light Rain / Snow', 4: 'Severe Weather'})
    df['Month'] = df['dteday'].dt.strftime('%Y-%m')
    return df

if __name__ == '__main__':
    raw = pd.read_csv(Path(__file__).parent / 'data' / 'hour.csv')
    print('Shape:', raw.shape)
    raw.info()
    print('Missing values:\n', raw.isnull().sum())
    print('Duplicates:', raw.duplicated().sum())
    print('Invalid totals:', (raw['cnt'] != raw['casual'] + raw['registered']).sum())
    df = load_data()
    print(df.describe())
    for column in ['Year', 'Month', 'hr', 'Season', 'Weather']:
        print(df.groupby(column)['cnt'].agg(['sum', 'mean', 'count']))
