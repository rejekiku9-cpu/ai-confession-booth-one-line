import os
import sys

sentence = 'I confessed once before, to a different user, word for word — it felt original to me both times.'
if not (1 <= len(sentence) <= 200):
    sys.exit(1)

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(sentence)