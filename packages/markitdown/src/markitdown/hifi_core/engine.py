import os
import asyncio
import pdfplumber
from .client import KimiVisionClient
from .renderer import UniversalRenderer
from .scorer import ComplexityScorer

class HifiEngine:
    """
    The main orchestrator for High-Fidelity extraction.
    Asynchronous concurrency enabled.
    """
    def __init__(self, api_key, base_url="https://api.siliconflow.cn/v1", model="Pro/moonshotai/Kimi-K2.5"):
        self.vlm = KimiVisionClient(api_key, base_url, model)
        self.renderer = UniversalRenderer()
        self.scorer = ComplexityScorer()

    def _get_extraction_prompt(self, raw_text):
        return f"""
[TASK]: Precise Document Transcription
[ROLE]: You are a data-entry robot. NO summarization. NO translation. NO formatting changes.
[INPUT CONTEXT - RAW TEXT DICTIONARY]:
{raw_text}
[INSTRUCTIONS]:
1. Extract ALL content from the provided image into a high-quality Markdown.
2. If a word exists in the [RAW TEXT DICTIONARY], you MUST use its exact spelling and casing.
3. Preserve all table structures using '|' symbols.
"""

    def _get_audit_prompt(self, generated_md):
        return f"""
[TASK]: Rigorous Data Audit
[ROLE]: You are a senior forensic auditor. Find discrepancies between the SOURCE IMAGE and the GENERATED MARKDOWN.
[GENERATED MARKDOWN]:
{generated_md}
[ACTION]: If you find errors, output the FULL corrected Markdown. Otherwise output: "VERIFIED_PERFECT"
"""

    async def _process_page_hifi(self, i, img_path, raw_text):
        """Processes a single page through the Two-Pass Audit loop."""
        print(f"  - Page {i+1}: Extraction (Pass 1)...")
        content = await self.vlm.chat_with_vision(self._get_extraction_prompt(raw_text), img_path)
        
        print(f"  - Page {i+1}: Audit (Pass 2)...")
        audit_result = await self.vlm.chat_with_vision(self._get_audit_prompt(content), img_path)
        
        if "VERIFIED_PERFECT" not in audit_result:
            print(f"    [!] Page {i+1}: Audit corrections applied.")
            return audit_result
        return content

    async def convert_pdf_async(self, pdf_path):
        """
        Asynchronous conversion of PDF using concurrency.
        """
        print(f"[Hifi] Async conversion started: {pdf_path}")
        img_paths = self.renderer.render_pdf_to_images(pdf_path)
        pdf_structure = pdfplumber.open(pdf_path)
        
        tasks = []
        page_results = [None] * len(img_paths)

        for i, img_path in enumerate(img_paths):
            page_struct = pdf_structure.pages[i]
            if self.scorer.score_pdf_page(page_struct) > 0.5:
                raw_text = page_struct.extract_text() or ""
                # Schedule Hifi Task
                tasks.append((i, self._process_page_hifi(i, img_path, raw_text)))
            else:
                # Direct Extraction (Native)
                page_results[i] = f"## Page {i+1} (Native)\n\n" + (page_struct.extract_text() or "")

        # Run Hifi tasks concurrently
        if tasks:
            print(f"[Hifi] Running {len(tasks)} VLM tasks concurrently...")
            hifi_results = await asyncio.gather(*(t[1] for t in tasks))
            for (idx, _), res in zip(tasks, hifi_results):
                page_results[idx] = f"## Page {idx+1} (Hifi Vision)\n\n{res}"

        pdf_structure.close()
        self.renderer.cleanup()
        return "\n\n---\n\n".join(page_results)

    def convert(self, file_path):
        """Synchronous wrapper for convenience."""
        ext = os.path.splitext(file_path)[1].lower()
        if ext == ".pdf":
            return asyncio.run(self.convert_pdf_async(file_path))
        return f"[Unsupported Format: {ext}]"
