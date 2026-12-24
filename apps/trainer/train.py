import json

with open('dataset.json') as f:
    data=json.load(f)

print('Training samples:', len(data))
print('Training pipeline ready')
