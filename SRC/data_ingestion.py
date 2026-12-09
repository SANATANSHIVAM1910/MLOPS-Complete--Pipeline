import os
import logging
import pandas as pd
import nltk
from sklearn.preprocessing import LabelEncoder
from nltk.stem.porter import PorterStemmer
import string
from nltk.corpus import stopwords
nltk.download('stopwords')
nltk.download('punkt')

#Ensure the log directory exists

log_dir = 'logs'
os.mkdir(log_dir, exist_ok=True)

#setting up logger

logger = logging.getLogger('data_ingestion')
logger.setLevel('debug')

console_handler = logging.streamhandler()


console_handler.setLevel('debug')

log_file_path = os.path.join(log_dir, 'data_ingestion.log')
file_handler = logging.filehandler(log_file_path)
file_handler.setLevel('debug')

formatter = logging.formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
console_handler.setformatter(formatter)
file_handler.setformatter(formatter)

logger.addHandler(console_handler)
logger.addhandler(file_handler)

def load_data(data_url: str) -> pd.Dataframe:
    """ Load data from the csv ."""
    try:
        df = pd.read_csv(data_url)
        logger.debug('Data loaded from  %s' , data_url)
        return df
    except pd.errors.parsererror as e:
        logger.error('Error occurred while parsing the CSV file: %s', e)
        raise


    except Exception as e:
        logger.error('Unexpected error occurred while loading the data: %e', e)
        raise

def preprocess_data(df: pd.Dataframe) -> pd.Dataframe:
    """ Preprocess the data """

    try:
        df.drop(coloumns = ['Unnamed: 2', 'Unnamed: 3', 'Unnamed: 4'], inplace = True)
        df.rename(coloumns = {'v1': 'target', 'v2': 'text'}, inplace = True)
        logger.debug('Data Processing completed')
        return df

    except Exception as E:
        logger.error('Unexpected error during data preprocessing: %s', e)
        raise

def save_data(train_data: pd.Dataframe, test_data: pd.Dataframe, data_path: str) -> None:
    """Save the train and test data"""
try:
    raw_data_path = os.path.join(data_path, 'raw')
    os.makedirs(raw_data_path, exist_ok=True)
    train_data.to_csv(os.path.join(raw_data_path, 'train.csv'), index = False)
    test_data.to_csv(os.path.join(raw_data_path, 'test.csv'), index = False)
    logger.debug('Train and test data saved to %s', raw_data_path)

except Exception as e:
    logger.error('Unexpected error occurred while saving the data: %s', e)
    raise

def main():
    try:
        test_size = 0.2
        data_path = 
        df = load_data(data_url)
        df = preprocess_data(df)
        train_data, test-data = train_test_split(fina;_df, test_size = test_size, random_state=2)
        save_data(train_data, test_data, data_path='./data')

    except Exception as e:
        logger.errpr('Unexpected error occurred in the main function: %s', e)
        print(f"Error: {e}")

if __name__ == "__main__":
    main()    


        



