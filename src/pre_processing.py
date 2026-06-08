import pandas as pd
import numpy as np


raw_data = pd.read_excel("datasets/Radiotherapy1403.10.15.xlsx")

# Firstly clean the column names
raw_data.columns = raw_data.columns.str.strip()