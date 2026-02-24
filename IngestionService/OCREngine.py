import easyocr

class OCREngine:
    def __init__(self):

        self.reader = easyocr.Reader(['en'], gpu=False)

    def extract_text(self, file_path):
        result = self.reader.readtext(file_path, detail=0)
        return " ".join(result)


