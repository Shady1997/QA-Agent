from pathlib import Path
from docx import Document
import fitz

RESOURCES_DIR = Path("app/resources")
MARKDOWN_DIR = Path("app/markdown")

MARKDOWN_DIR.mkdir(exist_ok=True)


def convert_docx_to_md(file_path: Path):
    doc = Document(file_path)

    text = "\n".join([
        paragraph.text for paragraph in doc.paragraphs
    ])

    output = MARKDOWN_DIR / f"{file_path.stem}.md"

    output.write_text(text, encoding="utf-8")


def convert_pdf_to_md(file_path: Path):
    pdf = fitz.open(file_path)

    text = ""

    for page in pdf:
        text += page.get_text()

    output = MARKDOWN_DIR / f"{file_path.stem}.md"

    output.write_text(text, encoding="utf-8")


def convert_txt_to_md(file_path: Path):
    text = file_path.read_text(encoding="utf-8")

    output = MARKDOWN_DIR / f"{file_path.stem}.md"

    output.write_text(text, encoding="utf-8")


def process_resources():

    for file in RESOURCES_DIR.iterdir():

        suffix = file.suffix.lower()

        if suffix == ".docx":
            convert_docx_to_md(file)

        elif suffix == ".pdf":
            convert_pdf_to_md(file)

        elif suffix == ".txt":
            convert_txt_to_md(file)

        print(f"Converted: {file.name}")