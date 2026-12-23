"""One shared, versioned educational dataset for the API and offline app.

References do not certify diagnosis, local applicability, or pesticide approval.
The historical hand-maintained Python copy was removed to prevent content drift.
"""
import json
from pathlib import Path

DATA = json.loads((Path(__file__).resolve().parent.parent / 'src/data/knowledge.json').read_text())
KNOWLEDGE_VERSION = DATA['version']
ARTICLES = DATA['articles']
CATEGORIES = DATA['categories']
