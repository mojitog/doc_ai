from pathlib import Path
from docling.document_converter import DocumentConverter
from docling_core.types.doc import DoclingDocument


#start with AMAZON 2021 
RAW_DATA_FILE = Path('./src/data/raw/AMAZON_2021.pdf')

PROCESSED_DIR = Path('./src/data/processed')
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

CSV_DIR = Path('./src/data/processed/csv')
CSV_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_JSON_FILE = PROCESSED_DIR / f"{RAW_DATA_FILE.stem}.json"
OUTPUT_MD_FILE = PROCESSED_DIR / f"{RAW_DATA_FILE.stem}.md"


if OUTPUT_JSON_FILE.exists():
    print(f"Output JSON file already exists: {OUTPUT_JSON_FILE}")
    document = DoclingDocument.load_from_json(OUTPUT_JSON_FILE)
else:
    print(f"Converting document: {RAW_DATA_FILE}")
    converter = DocumentConverter()
    result = converter.convert(RAW_DATA_FILE)
    document = result.document

    document.save_as_json(OUTPUT_JSON_FILE)
    document.save_as_markdown(OUTPUT_MD_FILE)

    print(f"Document saved as JSON and Markdown: {OUTPUT_JSON_FILE}")


print("Pages:", len(document.pages))
print("Text elements:", len(document.texts))
print("Tables:", len(document.tables))
print("Pictures:", len(document.pictures))

for i, table in enumerate(document.tables):
    df = table.export_to_dataframe(doc=document)
    df.to_csv(CSV_DIR / f"{RAW_DATA_FILE.stem}_table_{i}.csv", index=False)
    print(f"Table {i} saved as CSV!")