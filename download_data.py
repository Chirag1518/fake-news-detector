# save as download_data.py and run it
import urllib.request
import zipfile
import os

URL = 'https://www.cs.ucsb.edu/~william/data/liar_dataset.zip'
ZIP = 'data/raw/liar_dataset.zip'

print('Downloading LIAR dataset...')
urllib.request.urlretrieve(URL, ZIP)
print('Download complete. Extracting...')

with zipfile.ZipFile(ZIP, 'r') as z:
    z.extractall('data/raw/')

os.remove(ZIP)
print('Done. Files in data/raw/:')
for f in os.listdir('data/raw/'):
    size = os.path.getsize(f'data/raw/{f}')
    print(f'  {f}  ({size/1024:.1f} KB)')