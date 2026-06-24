import logging
import pandas as pd
import requests

def extract():

    try:

        response = requests.get('https://jsonplaceholder.typicode.com/users')
        data = response.json()
        df = pd.DataFrame(data)
        logging.info(f'Extracted {len(df)} rows')
        return df
    
    except Exception as e:

        logging.error(f'Extraction failed: {e}')
        return None