import logging

import pandas as pd
from zenml import step

"""
Class to ingest data from a CSV file.
Exemple for usage : 
data = IngestData(data_path) --initiation
data = data.get_data() --recupération
"""
class IngestData:
    def __init__(self, data_path: str):
        self.data_path = data_path

    def get_data(self) -> pd.DataFrame:
        logging.info(f"Ingesting data from {self.data_path}")
        return pd.read_csv(self.data_path)
    

@step
def ingest_data(data_path: str) -> pd.DataFrame : 
    """
    Ingesting the data from the data_path.
    Args : 
        data_path: path to the data
    Returns : 
        pd.DataFrame: the ingested data
    """

    try:
        return IngestData(data_path).get_data()
    except Exception as e :
        logging.error(f"Error While ingesting data : {e}")
        raise e 
    
