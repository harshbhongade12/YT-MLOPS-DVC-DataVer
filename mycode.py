import pandas as pd
import os

#create a sample dataframe with column and names

data={'name': ["alice", "bob","charlice"],
      "Age": [24, 25, 26],
      "City": ["New York", "Los Angeles", "Chicago"]
      }

df =pd.DataFrame(data)



data_dir = 'data'
# create the data directory if it doesn't exist
os.makedirs(data_dir, exist_ok=True)
#define the file path
file_path = os.path.join(data_dir, 'sample_data.csv')

#save the dataframe to a csv file
df.to_csv(file_path, index=False)
print(f"Dataframe saved to {file_path}")