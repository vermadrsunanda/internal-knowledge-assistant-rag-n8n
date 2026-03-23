from pathlib import Path
from docx import Document
from pypdf import PdfReader


def read_docx(path: Path) -> str:
    doc = Document(path)
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    return "\n".join(paragraphs)


def read_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        if text.strip():
            pages.append(text.strip())
    return "\n".join(pages)


def read_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


def load_documents(folder: str = "data/sample_docs") -> list[dict]:
    docs = []
    folder_path = Path(folder)

    if not folder_path.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")

    for path in folder_path.iterdir():
        if not path.is_file():
            continue

        suffix = path.suffix.lower()

        try:
            if suffix == ".docx":
                text = read_docx(path)
            elif suffix == ".pdf":
                text = read_pdf(path)
            elif suffix == ".txt":
                text = read_txt(path)
            else:
                continue

            if text.strip():
                docs.append(
                    {
                        "file_name": path.name,
                        "source_path": str(path),
                        "doc_type": suffix.replace(".", ""),
                        "text": text,
                    }
                )
        except Exception as e:
            print(f"Error reading {path.name}: {e}")

    return docs


if __name__ == "__main__":
    documents = load_documents()
    print(f"Loaded {len(documents)} document(s).")
    for doc in documents:
        print(f"- {doc['file_name']} ({doc['doc_type']})")