
# python3 -m pip install -r requirements.txt

# requirements.txt
# pymupdf
# fitz

# python3 .\extract-all-image-to-folders.py '.\Artbook - Metro Exodus Artbook.pdf' "./out"

import fitz
from PIL import Image
import os
import sys

def pdf_to_images(pdf_path, output_dir, dpi=300):
    """
    Convertit chaque page d'un PDF en image PNG.
    - pdf_path : chemin du fichier PDF
    - output_dir : dossier de sortie
    - dpi : résolution (ex: 150, 300)
    """
    if not os.path.exists(pdf_path):
        print(f"Erreur : fichier non trouvé : {pdf_path}")
        return

    os.makedirs(output_dir, exist_ok=True)

    pdf_document = fitz.open(pdf_path)
    base_name = os.path.splitext(os.path.basename(pdf_path))[0]

    print(f"Ouvert : {pdf_path} ({pdf_document.page_count} pages)")
    print(f"Export : {output_dir}")

    zoom = dpi / 72
    mat = fitz.Matrix(zoom, zoom)

    for page_num in range(pdf_document.page_count):
        page = pdf_document.load_page(page_num)
        pix = page.get_pixmap(matrix=mat)

        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        img_path = os.path.join(output_dir, f"{base_name}_page{page_num+1:03d}.png")
        img.save(img_path, "PNG")

        print(f"Page {page_num+1}/{pdf_document.page_count} → {img_path}")

    pdf_document.close()
    print("✓ Conversion terminée.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage :")
        print("  python pdf_to_images.py <chemin_pdf> [dossier_export]")
        sys.exit(1)

    pdf_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) >= 3 else "pdf_images"

    pdf_to_images(pdf_path, output_dir)