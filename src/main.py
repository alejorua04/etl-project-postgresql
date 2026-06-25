import logging
from pathlib import Path
from src.extract import extract
from src.transform import transform
from src.load import load

path = Path(__file__).resolve().parent.parent
path_file = path / 'logs' / 'etl.log'

logging.basicConfig(
    filename= path_file,
    level= logging.INFO,
    format= "%(asctime)s - %(levelname)s - %(message)s"
)

def run_etl():

    logging.info('Starting ETL pipeline')

    df = extract()
    if df is None:

        logging.error('Extraction failed')
        return
    
    df = transform(df)
    load(df)

    logging.info('Finished ETL pipeline')

if __name__ == '__main__':

    run_etl()