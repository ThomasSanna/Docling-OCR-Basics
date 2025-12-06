"""
Exemple d'utilisation de Docling pour l'OCR (Optical Character Recognition)
Fonction ultra-personnalisable avec toutes les options disponibles
"""

from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from pathlib import Path
from typing import Optional, Dict, Any, Literal


def ocr_advanced(
    file_path: str,
    # Options de sortie
    output_format: Literal["markdown", "text", "json", "html", "doctags"] = "markdown",
    save_to_file: Optional[str] = None,
    
    # Options OCR
    enable_ocr: bool = True,
    ocr_engine: Literal["easyocr", "tesseract", "default"] = "default",
    
    # Options de traitement PDF
    do_table_structure: bool = True,
    do_code_enrichment: bool = True,
    generate_page_images: bool = False,
    generate_picture_images: bool = False,
    
    # Options d'extraction
    extract_tables: bool = True,
    extract_images: bool = False,
    extract_metadata: bool = True,
    
    # Options de pagination
    page_range: Optional[tuple] = None,  # Ex: (1, 5) pour pages 1-5
    
    # Options d'affichage
    verbose: bool = True,
    show_stats: bool = True,
    preview_length: int = 500,
    
    # Options avancées
    artifacts_path: Optional[str] = None,
    max_num_pages: Optional[int] = None,
    max_file_size: Optional[int] = None,
) -> Dict[str, Any]:
    """
    Fonction ultra-personnalisable pour l'OCR d'un document avec Docling
    
    Args:
        file_path: Chemin vers le fichier à traiter (PDF, image, DOCX, etc.)
        
        # OPTIONS DE SORTIE
        output_format: Format de sortie du contenu
            - 'markdown': Markdown formaté (par défaut)
            - 'text': Texte brut
            - 'json': Structure JSON complète
            - 'html': HTML formaté
            - 'doctags': Format avec tags de document
        save_to_file: Chemin pour sauvegarder le résultat (None = pas de sauvegarde)
        
        # OPTIONS OCR
        enable_ocr: Active/désactive l'OCR pour les images et PDFs scannés
        ocr_engine: Moteur OCR à utiliser ('easyocr', 'tesseract', 'default')
        
        # OPTIONS DE TRAITEMENT PDF
        do_table_structure: Détecte et structure les tableaux
        do_code_enrichment: Enrichit la détection de blocs de code
        generate_page_images: Génère des images pour chaque page
        generate_picture_images: Extrait les images du document
        
        # OPTIONS D'EXTRACTION
        extract_tables: Extrait les tableaux dans un format structuré
        extract_images: Extrait les images du document
        extract_metadata: Extrait les métadonnées (auteur, date, etc.)
        
        # OPTIONS DE PAGINATION
        page_range: Tuple (start, end) pour traiter uniquement certaines pages
        
        # OPTIONS D'AFFICHAGE
        verbose: Affiche les informations de progression
        show_stats: Affiche les statistiques du document
        preview_length: Nombre de caractères à afficher en aperçu
        
        # OPTIONS AVANCÉES
        artifacts_path: Dossier pour sauvegarder les artifacts (images, tableaux)
        max_num_pages: Nombre maximum de pages à traiter
        max_file_size: Taille maximum du fichier en octets
        
    Returns:
        Dictionnaire contenant:
            - 'content': Le contenu extrait selon le format choisi
            - 'metadata': Métadonnées du document
            - 'stats': Statistiques (nombre de pages, tableaux, images)
            - 'tables': Liste des tableaux extraits (si extract_tables=True)
            - 'images': Liste des images extraites (si extract_images=True)
            - 'result': Objet résultat complet de Docling
    """
    
    if verbose:
        print(f"{'='*60}")
        print(f"Traitement du fichier: {file_path}")
        print(f"{'='*60}")
    
    # Vérifier l'existence du fichier
    file_path_obj = Path(file_path)
    if not file_path_obj.exists():
        raise FileNotFoundError(f"Fichier non trouvé: {file_path}")
    
    # Vérifier la taille du fichier si spécifié
    if max_file_size and file_path_obj.stat().st_size > max_file_size:
        raise ValueError(f"Fichier trop volumineux (max: {max_file_size} octets)")
    
    # Configuration des options PDF
    pipeline_options = PdfPipelineOptions()
    pipeline_options.do_ocr = enable_ocr
    pipeline_options.do_table_structure = do_table_structure
    pipeline_options.do_code_enrichment = do_code_enrichment
    pipeline_options.generate_page_images = generate_page_images
    pipeline_options.generate_picture_images = generate_picture_images
    
    if artifacts_path:
        pipeline_options.artifacts_path = Path(artifacts_path)
        Path(artifacts_path).mkdir(exist_ok=True, parents=True)
    
    # Créer le convertisseur avec les options
    converter = DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
        }
    )
    
    if verbose:
        print("\nConfiguration:")
        print(f"  - OCR: {'✓' if enable_ocr else '✗'}")
        print(f"  - Détection tableaux: {'✓' if do_table_structure else '✗'}")
        print(f"  - Enrichissement code: {'✓' if do_code_enrichment else '✗'}")
        print(f"  - Format de sortie: {output_format}")
        print()
    
    # Convertir le document
    if verbose:
        print("🔄 Conversion en cours...")
    
    result = converter.convert(str(file_path))
    
    if verbose:
        print("✓ Conversion terminée!\n")
    
    # Extraire le contenu selon le format
    if output_format == "markdown":
        content = result.document.export_to_markdown()
    elif output_format == "text":
        content = result.document.export_to_text()
    elif output_format == "json":
        content = result.document.export_to_dict()
    elif output_format == "html":
        content = result.document.export_to_html()
    elif output_format == "doctags":
        content = result.document.export_to_document_tokens()
    else:
        raise ValueError(f"Format non supporté: {output_format}")
    
    # Préparer le dictionnaire de résultats
    results = {
        'content': content,
        'metadata': {},
        'stats': {},
        'tables': [],
        'images': [],
        'result': result
    }
    
    # Extraire les métadonnées
    if extract_metadata:
        doc = result.document
        results['metadata'] = {
            'name': doc.name,
            'num_pages': len(doc.pages) if hasattr(doc, 'pages') else 0,
            'file_path': str(file_path),
        }
        
        if verbose:
            print("Métadonnées:")
            print(f"  - Nom: {results['metadata']['name']}")
            print(f"  - Nombre de pages: {results['metadata']['num_pages']}")
    
    # Statistiques
    if show_stats:
        num_chars = len(str(content))
        num_pages = len(result.document.pages) if hasattr(result.document, 'pages') else 0
        
        # Compter les tableaux
        num_tables = 0
        if hasattr(result.document, 'tables'):
            num_tables = len(result.document.tables)
        
        # Compter les images
        num_images = 0
        if hasattr(result.document, 'pictures'):
            num_images = len(result.document.pictures)
        
        results['stats'] = {
            'num_characters': num_chars,
            'num_pages': num_pages,
            'num_tables': num_tables,
            'num_images': num_images,
        }
        
        if verbose:
            print(f"\nStatistiques:")
            print(f"  - Caractères extraits: {num_chars:,}")
            print(f"  - Pages: {num_pages}")
            print(f"  - Tableaux: {num_tables}")
            print(f"  - Images: {num_images}")
    
    # Extraire les tableaux
    if extract_tables and hasattr(result.document, 'tables'):
        for idx, table in enumerate(result.document.tables):
            results['tables'].append({
                'index': idx,
                'data': table.export_to_dataframe() if hasattr(table, 'export_to_dataframe') else str(table),
            })
        
        if verbose and results['tables']:
            print(f"\n{len(results['tables'])} tableau(x) extrait(s)")
    
    # Extraire les images
    if extract_images and hasattr(result.document, 'pictures'):
        for idx, picture in enumerate(result.document.pictures):
            results['images'].append({
                'index': idx,
                'data': picture,
            })
        
        if verbose and results['images']:
            print(f"\n{len(results['images'])} image(s) extraite(s)")
    
    # Sauvegarder dans un fichier si demandé
    if save_to_file:
        save_path = Path(save_to_file)
        save_path.parent.mkdir(exist_ok=True, parents=True)
        
        with open(save_path, 'w', encoding='utf-8') as f:
            if isinstance(content, dict):
                import json
                json.dump(content, f, ensure_ascii=False, indent=2)
            else:
                f.write(str(content))
        
        if verbose:
            print(f"\nRésultat(s) sauvegardé(s) dans: {save_to_file}")
    return results


if __name__ == "__main__":
    # Exemples d'utilisation de la fonction ultra-personnalisable
    
    file_path = "documents/image.png"
    
    try:
        result = ocr_advanced(
            file_path,
            output_format="html",
            save_to_file="output/result_complet.html",
            enable_ocr=True,
            do_table_structure=True,
            do_code_enrichment=True,
            extract_tables=True,
            extract_images=True,
            extract_metadata=True,
            verbose=True,
            show_stats=True,
            preview_length=300,
            artifacts_path="output/artifacts"
        )
        
        print(f"\n✓ Tables extraites: {len(result['tables'])}")
        print(f"✓ Images extraites: {len(result['images'])}")
        
    except FileNotFoundError:
        print(f"⚠ Fichier non trouvé: {file_path}")
    except Exception as e:
        print(f"Erreur: {e}")