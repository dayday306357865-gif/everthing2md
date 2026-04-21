import pdfplumber

class ComplexityScorer:
    """
    Decides if a page needs 'Hifi' treatment.
    Uses structural signals from the document.
    """
    @staticmethod
    def score_pdf_page(pdf_page):
        """
        Signals for high complexity:
        1. Presence of tables with small/numeric data.
        2. High density of graphic paths or images.
        3. Complex multi-column layouts.
        """
        tables = pdf_page.find_tables()
        images = pdf_page.images
        
        # Simple heuristic: if it has tables or images, it's a candidate for Hifi
        # In a production version, we'd analyze table cell density.
        if len(tables) > 0 or len(images) > 0:
            return 1.0  # Force Hifi
        
        return 0.0  # Native is fine
