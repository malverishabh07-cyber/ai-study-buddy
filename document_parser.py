import io
import base64
from PIL import Image
import pypdf
from pptx import Presentation
from typing import Dict, Any, Tuple

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extracts text content page-by-page from a PDF file."""
    try:
        reader = pypdf.PdfReader(io.BytesIO(file_bytes))
        extracted_pages = []
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text and text.strip():
                extracted_pages.append(f"--- Page {i+1} ---\n{text.strip()}")
        if not extracted_pages:
            return "⚠️ PDF contained no readable text (it might be a scanned document image)."
        return "\n\n".join(extracted_pages)
    except Exception as e:
        return f"⚠️ Error parsing PDF: {str(e)}"

def extract_text_from_pptx(file_bytes: bytes) -> str:
    """Extracts text content slide-by-slide from a PowerPoint (.pptx) file."""
    try:
        prs = Presentation(io.BytesIO(file_bytes))
        slide_texts = []
        for i, slide in enumerate(prs.slides):
            slide_content = []
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text.strip():
                    slide_content.append(shape.text.strip())
            if slide_content:
                slide_texts.append(f"--- Slide {i+1} ---\n" + "\n".join(slide_content))
        if not slide_texts:
            return "⚠️ PowerPoint presentation contained no text frames."
        return "\n\n".join(slide_texts)
    except Exception as e:
        return f"⚠️ Error parsing PowerPoint file: {str(e)}"

def encode_image_to_base64(file_bytes: bytes) -> Tuple[str, str]:
    """Encodes image bytes to a base64 Data URL and returns (format, data_url)."""
    try:
        image = Image.open(io.BytesIO(file_bytes))
        img_format = (image.format or "PNG").lower()
        if img_format == "jpeg":
            img_format = "jpg"
        b64_str = base64.b64encode(file_bytes).decode('utf-8')
        data_url = f"data:image/{img_format};base64,{b64_str}"
        return img_format, data_url
    except Exception as e:
        return "png", ""

def parse_uploaded_file(file_name: str, file_bytes: bytes) -> Dict[str, Any]:
    """
    Parses an uploaded file (PDF, PPTX, Image) and returns a structured payload dictionary.
    """
    ext = file_name.split(".")[-1].lower()
    
    if ext == "pdf":
        text = extract_text_from_pdf(file_bytes)
        return {
            "type": "document",
            "name": file_name,
            "text": f"📄 [Uploaded PDF Document: {file_name}]\n\n{text}",
            "preview": f"PDF Document ({len(file_bytes)} bytes)"
        }
    elif ext in ["pptx", "ppt"]:
        text = extract_text_from_pptx(file_bytes)
        return {
            "type": "document",
            "name": file_name,
            "text": f"📊 [Uploaded PowerPoint Presentation: {file_name}]\n\n{text}",
            "preview": f"PowerPoint Presentation ({len(file_bytes)} bytes)"
        }
    elif ext in ["png", "jpg", "jpeg", "webp"]:
        img_format, data_url = encode_image_to_base64(file_bytes)
        return {
            "type": "image",
            "name": file_name,
            "data_url": data_url,
            "text": f"🖼️ [Uploaded Image Attachment: {file_name}]",
            "preview": f"Image ({file_name})"
        }
    else:
        # Fallback text reading
        try:
            decoded = file_bytes.decode('utf-8', errors='ignore')
            return {
                "type": "document",
                "name": file_name,
                "text": f"📁 [Uploaded File: {file_name}]\n\n{decoded}",
                "preview": f"Text File ({file_name})"
            }
        except Exception:
            return {
                "type": "document",
                "name": file_name,
                "text": f"📁 [Uploaded File: {file_name}]",
                "preview": f"Binary File ({file_name})"
            }
