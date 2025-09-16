
pip install pytesseract pillow

!apt-get install tesseract-ocr -y
!apt-get install libtesseract-dev -y
!pip install pytesseract
!pip install Pillow
!pip install transformers
!pip install python-docx

!tesseract --version

import pytesseract
from PIL import Image
from transformers import pipeline
import pytesseract
from PIL import Image
import docx

        # OCR

def extract_text_from_image(image_path):
    return pytesseract.image_to_string(Image.open(image_path))

# DOCX
def extract_text_from_docx(docx_path):
    doc = docx.Document(docx_path)
    return "\n".join([p.text for p in doc.paragraphs])

# Summarization
def summarize_text(text):
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    summary = summarizer(text, max_length=150, min_length=50, do_sample=False)
    return summary[0]['summary_text']

# Question Generation
def generate_questions(text):
    qg_pipeline = pipeline("text2text-generation", model="valhalla/t5-base-qg-hl")
    easy_q = qg_pipeline(f"Generate 5 easy questions from: {text}", max_length=128)[0]['generated_text']
    medium_q = qg_pipeline(f"Generate 5 medium difficulty questions from: {text}", max_length=128)[0]['generated_text']
    hard_q = qg_pipeline(f"Generate 5 hard and analytical questions from: {text}", max_length=128)[0]['generated_text']
    return {"easy": easy_q, "medium": medium_q, "hard": hard_q}

# Main
def main(image_path=None, docx_path=None, text=None):
    if image_path:
        extracted_text = extract_text_from_image(image_path)
    elif docx_path:
        extracted_text = extract_text_from_docx(docx_path)
    else:
        extracted_text = text

    print("\nExtracted Text:\n", extracted_text)
    summarized_text = summarize_text(extracted_text)
    print("\nSummarized Text:\n", summarized_text)
    questions = generate_questions(summarized_text)
    print("\nEasy Questions:\n", questions['easy'])
    print("\nMedium Questions:\n", questions['medium'])
    print("\nHard Questions:\n", questions['hard'])

# ✅ Run for your DOCX file
# main(docx_path="/content/GOD.jpeg")


        #OCR for image


from transformers import pipeline
import pytesseract
from PIL import Image
import docx
import os

# OCR for images
def extract_text_from_image(image_path):
    return pytesseract.image_to_string(Image.open(image_path))

# Extract text from DOCX
def extract_text_from_docx(docx_path):
    doc = docx.Document(docx_path)
    return "\n".join([p.text for p in doc.paragraphs])

# Summarization with dynamic max_length
def summarize_text(text):
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    input_length = len(text.split())
    max_len = min(150, input_length) if input_length > 10 else input_length
    summary = summarizer(text, max_length=max_len, min_length=max(20, input_length // 2), do_sample=False)
    return summary[0]['summary_text']

# Question Generation (using highlight format for better QG)
def generate_questions(text):
    qg_pipeline = pipeline("text2text-generation", model="valhalla/t5-base-qg-hl")

    # Highlight the full text for now
    highlighted_text = f"generate questions: {text} </s>"

    easy_q = qg_pipeline(f"Generate 5 easy questions: {highlighted_text}", max_new_tokens=80)[0]['generated_text']
    medium_q = qg_pipeline(f"Generate 5 medium difficulty questions: {highlighted_text}", max_new_tokens=100)[0]['generated_text']
    hard_q = qg_pipeline(f"Generate 5 hard and analytical questions: {highlighted_text}", max_new_tokens=120)[0]['generated_text']

    return {"easy": easy_q, "medium": medium_q, "hard": hard_q}

# Main function with auto-detection
def main(file_path=None, text=None):
    extracted_text = ""

    if file_path:
        ext = os.path.splitext(file_path)[1].lower()
        if ext in [".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".gif"]:
            print(f"Detected image file: {file_path}")
            extracted_text = extract_text_from_image(file_path)
        elif ext == ".docx":
            print(f"Detected DOCX file: {file_path}")
            extracted_text = extract_text_from_docx(file_path)
        else:
            raise ValueError("Unsupported file type. Use an image (.jpg, .png) or .docx file.")
    else:
        extracted_text = text

    print("\nExtracted Text:\n", extracted_text)

    # Summarize only if text is long
    summarized_text = summarize_text(extracted_text) if len(extracted_text.split()) > 50 else extracted_text
    print("\nSummarized Text:\n", summarized_text)

    questions = generate_questions(summarized_text)
    print("\nEasy Questions:\n", questions['easy'])
    print("\nMedium Questions:\n", questions['medium'])
    print("\nHard Questions:\n", questions['hard'])

# ✅ Example Runs:
# For image:
# main(file_path="/content/Simha.jpeg")

# For DOCX:
main(file_path="/content/Bailadugu_SomaSekhar_Resume (1).docx")

# For direct text:
# main(text="Machine learning is a subset of artificial intelligence...")
