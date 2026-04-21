# PRD: MarkItDown-Hifi (High-Fidelity Markdown Gateway)

## 1. Project Vision
To create a universal, zero-hallucination document-to-markdown engine that handles any file format with the precision of a human auditor. It prioritizes "visual truth" over "structural guesses," ensuring that what is seen in the document is exactly what is captured in the Markdown.

## 2. Problem Statement
Existing tools (including the original MarkItDown) suffer from:
- **Structural Fragmentation**: Complex layouts and borderless tables break during native parsing.
- **Hallucination**: LLMs often summarize or "fix" terminology, which is fatal for legal and technical bids.
- **Format Isolation**: Different logic for different extensions, failing on embedded or exotic objects.

## 3. Solution Architecture: Smart Hybrid Dual-Engine
MarkItDown-Hifi operates on a **Vision-First** principle.

### 3.1 Components
- **Universal Renderer**: Converts any document page (PDF, DOCX, PPTX, HTML) into a high-resolution (300 DPI) image.
- **Complexity Router**: Analyzes the page to decide if it's "Simple" (Native Parse) or "Complex" (VLM Parse).
- **Hifi-OCR Prompt Engine**: A specialized VLM controller that uses "Raw Text Dictionaries" to anchor LLM output and eliminate hallucinations.
- **Audit Loop**: A secondary verification pass where the VLM checks its own output against the source image for missing rows or data drift.

---

## 4. Functional Requirements

### 4.1 Visual-Logic Extraction (The VLM Path)
- **Feature**: Convert complex visual tables and charts into strict Markdown.
- **Constraint**: Temperature = 0.
- **Requirement**: Must use the "Dictionary-Assisted Extraction" method (injecting native text as a vocabulary reference to prevent typo hallucinations).

### 4.2 Universal Rendering
- **Feature**: Support for PDF (PyMuPDF), Word/PPT (Screenshot/Preview), and HTML (Playwright).
- **Goal**: Standardize "The Source of Truth" as an image, making the engine format-agnostic.

### 4.3 Recursive Handling
- **Feature**: Detect and extract embedded objects (e.g., an Excel file inside a PDF).
- **Goal**: Recursively process nested files through the Hifi pipeline.

---

## 5. Prompt Engineering Specification

### 5.1 Extraction Prompt (Hifi-Transcribe)
- **Role**: Precise Data Transcriptionist.
- **Rules**: NO summarization, NO term changes, NO omission of "ugly" formatting.
- **Input**: Page Image + Raw Text Vocabulary.

### 5.2 Audit Prompt (Data-Sentry)
- **Task**: Compare Image vs. Generated MD.
- **Checks**: Count rows/columns, verify decimal points, look for missed stamps/annotations.

---

## 6. Implementation Roadmap

### Phase 1: Multi-modal Infrastructure (Foundation)
- Implement `KimiVisionClient` (OpenAI-compatible).
- Build `UniversalRenderer` for PDF and Images.

### Phase 2: Router & Scorer (Optimization)
- Develop `ComplexityScorer` to minimize Token costs.
- Hook into `markitdown_src` core dispatcher.

### Phase 3: The Hifi Engine (Core)
- Implement Dictionary-assisted prompting.
- Build the 2-pass Audit Loop.

### Phase 4: Full Spectrum Support (Expansion)
- Add recursive object extraction.
- Support DOCX, PPTX, and HTML via screenshot rendering.

---

## 7. Technical Standards (Karpathy Style)
- **Minimalist**: Favor standard libraries; avoid "framework bloat."
- **Transparent**: Clear, first-principles logic. No "magic" wrappers.
- **Robust**: Heavy focus on error handling and state verification.
- **First-Principles**: Every line of code must serve the core mission of "Zero Hallucination."
