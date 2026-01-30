import gradio as gr
from multi_extractor import extract_multiple_claims
from utils.pdf_reader import read_pdf

def process_file(file):
    if file is None:
        return []

    filename = file.name.lower()

    if filename.endswith(".pdf"):
        with open(file.name, "rb") as f:
            text = read_pdf(f)
    else:
        with open(file.name, "r", encoding="utf-8") as f:
            text = f.read()

    results = extract_multiple_claims(text)
    return results

with gr.Blocks(title="Insurance Claim Extraction ") as demo:
    gr.Markdown("##  Insurance Claim Extraction ")
    gr.Markdown("Upload a file containing **multiple insurance claims** (.txt or .pdf)")

    file_input = gr.File(label="Upload File (.txt or .pdf)")
    output = gr.JSON(label="Extracted Claim Details (Multiple)")

    extract_btn = gr.Button("Extract")

    extract_btn.click(
        fn=process_file,
        inputs=file_input,
        outputs=output
    )

demo.launch()
