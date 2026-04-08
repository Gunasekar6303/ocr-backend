import numpy as np
import cv2
import pytesseract
from pdf2image import convert_from_bytes
from docx import Document
from openpyxl import load_workbook
import io


def extract_text(file_bytes, filename):
    try:
        filename = filename.lower()

        if filename.endswith((".png", ".jpg", ".jpeg")):
            nparr = np.frombuffer(file_bytes, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

            if img is None:
                return "Invalid image file"
            
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            return pytesseract.image_to_string(gray)
        
        elif filename.endswith(".pdf"):
            images = convert_from_bytes(file_bytes)

            full_text = ""
            for img in images:
                img = np.array(img)
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                text = pytesseract.image_to_string(gray)
                full_text += text + "\n"
            
            return full_text
        
        elif filename.endswith(".docs"):
            doc = Document(io.BytesIO(file_bytes))
            text = "\n".join([para.text for para in doc.paragraphs])
            return text
        
        elif filename.endswith((".xlsx", ".xls")):
            wb = load_workbook(io.BytesIO(file_bytes))
            text = ""

            for sheet in wb:
                for row in sheet.iter_rows(values_only=True):
                    row_text = " ".join([str(cell) for cell in row if cell])
                    text += row_text + "\n"
            
            return text
        
        else:
            return f"Unsupported file types: {filename}"
    
    except Exception as e:
        return f"Error preocessing file: {str(e)}"
