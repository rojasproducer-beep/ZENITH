"""Build the reference index (CSV) from the classified IMAGES REF folder."""
import json, os, csv
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CLS = os.path.join(ROOT, 'Zenith/Fit/evidence/refthumbs/classification.json')
OUT = os.path.join(ROOT, 'Zenith/Fit/evidence/REFERENCE-INDEX.csv')
cls = json.load(open(CLS))
with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['id', 'file', 'use', 'category', 'subject', 'style', 'stage_notes'])
    for c in cls:
        w.writerow([c['id'], c['orig'], c['use'], c['category'], c['subject'], c['style'], c.get('stage_notes', '')])
print('wrote', OUT, len(cls))
