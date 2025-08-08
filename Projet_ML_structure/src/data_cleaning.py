import logging as lg
from abc import ABC, abstractmethod
from typing import Union

import pandas as pd
import numpy as np
from  sklearn.model_selection import train_test_split

class DataStrategy(ABC):
    """
    Abstract base class for data cleaning strategies

    """
    @abstractmethod
    def handle_data(self, df: pd.DataFrame) -> Union[pd.DataFrame, pd.Series]:
        """
        Abstract method to clean data
        """
        pass


