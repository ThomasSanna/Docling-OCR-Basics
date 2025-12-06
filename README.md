# Docling OCR - Exemple d'utilisation

Ce projet montre comment utiliser Docling pour extraire du texte de documents (PDF, images) via OCR.

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

### Exemple simple

```python
from docling.document_converter import DocumentConverter

converter = DocumentConverter()
result = converter.convert("document.pdf")
text = result.document.export_to_text()
print(text)
```

### Exécuter les exemples

```bash
python ocr_example.py
```

## Fonctionnalités

- ✅ OCR de fichiers PDF
- ✅ OCR d'images (PNG, JPG, TIFF, etc.)
- ✅ Traitement par lot de plusieurs fichiers
- ✅ Export en Markdown, texte brut ou JSON
- ✅ Détection de tableaux
- ✅ Options de configuration avancées

## Formats supportés

- PDF
- Images: PNG, JPG, JPEG, TIFF, BMP

## Structure du projet

- `ocr_example.py` - Exemples d'utilisation de Docling
- `requirements.txt` - Dépendances du projet
