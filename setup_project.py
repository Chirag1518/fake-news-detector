# setup_project.py
import os

folders = [
    'data/raw',
    'data/processed',
    'notebooks',
    'src',
    'models/bert_finetuned',
    'app',
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)
    print(f'Created: {folder}/')

# Create empty placeholder files so Git tracks empty folders
open('src/__init__.py', 'w').close()
open('README.md', 'w').close()

print('\nProject structure created successfully.')