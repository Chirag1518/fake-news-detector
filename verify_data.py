# verify_data.py
import pandas as pd

cols = ['id','label','statement','subject','speaker','job',
        'state','party','barely_true_c','false_c',
        'half_true_c','mostly_true_c','pants_fire_c','context']

print('=' * 50)
for split in ['train', 'valid', 'test']:
    df = pd.read_csv(f'data/raw/{split}.tsv', sep='\t', header=None, names=cols)
    print(f'\n{split.upper()} SET')
    print(f'  Rows    : {len(df)}')
    print(f'  Columns : {len(df.columns)}')
    print(f'  Labels  : {df["label"].unique().tolist()}')
    print(f'  Sample  : "{df["statement"].iloc[0][:60]}..."')
    print(f'  Nulls   : {df["statement"].isna().sum()} missing statements')

print('\n' + '=' * 50)
print('Expected row counts:')
print('  train → 10,269   valid → 1,284   test → 1,267')