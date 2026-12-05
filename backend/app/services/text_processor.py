from pathlib import Path
import re 
BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "data" / "cleaned"

OUTPUT_DIR.mkdir(parents=True,exist_ok=True)


def  read_documents(document_id):
    input_file= INPUT_DIR / f"{document_id}.txt"
    output_file = OUTPUT_DIR / f"{document_id}.txt"

    with open(input_file,"r",encoding="utf-8") as f:
        text=f.read()

        text=text.strip()
        lines=[line.strip() for line in text.splitlines()]
        text="\n".join(lines)

        text=re.sub(r"\n{3,}","\n\n",text)
        save_document(text,output_file)
        

def save_document(text,output_file):

    with open(output_file ,"w",encoding="utf-8") as f:
        f.write(text)



for i in range(1,4):
    document_id=f"dop_kb_{i:03d}"
    read_documents(document_id)








