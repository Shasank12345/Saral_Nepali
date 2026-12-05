
import fitz
from pathlib import Path
import pytesseract
from PIL import Image, ImageOps, ImageFilter
from io import BytesIO

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_DIR = BASE_DIR / "data" / "documents"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

DPI = 400


def image_to_text(pix, pg_no, output_file):

    image_bytes = pix.tobytes("png")
    image = Image.open(BytesIO(image_bytes))

    # Image preprocessing
    image = ImageOps.grayscale(image)
    image = ImageOps.autocontrast(image)
    image = image.filter(ImageFilter.SHARPEN)

    text = pytesseract.image_to_string(
        image,
        lang="nep+eng",
        config="--oem 1 --psm 3"
    )

    extracted_text = text.strip()

    with open(output_file, "a", encoding="utf-8") as f:

        f.write("\n")
        f.write("=" * 50 + "\n")
        f.write(f"PAGE {pg_no + 1:^44}\n")
        f.write("=" * 50 + "\n\n")

        f.write(extracted_text)
        f.write("\n\n")

    print(f"Page {pg_no + 1} completed")


def convert_pdf_to_images(document_id):

    input_file = INPUT_DIR / f"{document_id}.pdf"
    output_file = OUTPUT_DIR / f"{document_id}.txt"
    output_file.write_text("", encoding="utf-8")

    document = fitz.open(input_file)

    print(f"Processing {document_id}: {len(document)} pages")

    for pg_no, pg in enumerate(document):

        zoom = DPI / 72
        matrix = fitz.Matrix(zoom, zoom)

        pix = pg.get_pixmap(
            matrix=matrix,
            colorspace=fitz.csRGB,
            alpha=False
        )

        image_to_text(pix, pg_no, output_file)

    document.close()

    print(f"Completed: {output_file}")


for i in range(1, 4):

    document_id = f"dop_kb_{i:03d}"

    convert_pdf_to_images(document_id)
