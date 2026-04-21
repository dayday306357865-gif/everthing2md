import sys
import os
import time

# Ensure our source code is in the path
sys.path.append(os.path.abspath(r"D:\demo\markdown\markitdown_src\packages\markitdown\src"))

from markitdown.hifi_core import HifiEngine

# Config
API_KEY = "sk-jlfgfczefwhxxmxfasmhxatysjwpkttdgkpetplthqyahjho"
PDF_FILE = r"D:\demo\graphiti\tests\data\电梯招标书.pdf"

def main():
    print("=== MarkItDown-Hifi End-to-End Test ===")
    start_time = time.time()
    
    engine = HifiEngine(api_key=API_KEY)
    
    try:
        # Use the unified sync wrapper which handles the async loop internally
        result = engine.convert(PDF_FILE)
        
        output_file = "hifi_final_delivery_test.md"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result)
            
        end_time = time.time()
        print(f"\n[SUCCESS] Conversion complete in {end_time - start_time:.2f} seconds.")
        print(f"Results saved to: {output_file}")
        
    except Exception as e:
        print(f"\n[ERROR] Test failed: {str(e)}")

if __name__ == "__main__":
    main()
