import os
import fitz  # PyMuPDF

class UniversalRenderer:
    """
    Standardizes 'The Source of Truth' as high-res images.
    Supports PDF; extensible to DOCX/PPTX.
    """
    def __init__(self, output_dir="temp_hifi"):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def render_pdf_to_images(self, pdf_path, dpi=300):
        """
        Renders PDF pages to high-quality PNGs.
        """
        doc = fitz.open(pdf_path)
        image_paths = []
        
        # Matrix for scaling (DPI / 72)
        zoom = dpi / 72
        matrix = fitz.Matrix(zoom, zoom)

        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            pix = page.get_pixmap(matrix=matrix)
            
            output_path = os.path.join(self.output_dir, f"page_{page_num}.png")
            pix.save(output_path)
            image_paths.append(output_path)
            
        doc.close()
        return image_paths

    def cleanup(self):
        if os.path.exists(self.output_dir):
            for f in os.listdir(self.output_dir):
                os.remove(os.path.join(self.output_dir, f))
            os.rmdir(self.output_dir)
