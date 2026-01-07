from gtts import gTTS
import PyPDF2

# ---- CHANGE THESE PATHS ----
PDF_FILE = "EDC it-1 2m.pdf"        # Your PDF file name
OUTPUT_AUDIO = "audiobook.mp3"
LANGUAGE = "en"               # English

def pdf_to_audio(pdf_path, output_audio):
    text = ""

    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "

    if not text.strip():
        print("❌ No readable text found in PDF")
        return

    print("🔊 Generating audiobook...")

    tts = gTTS(text=text, lang=LANGUAGE)
    tts.save(output_audio)

    print("✅ Audiobook created successfully!")
    print("📁 File saved as:", output_audio)

# Run function
pdf_to_audio(PDF_FILE, OUTPUT_AUDIO)
