#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys

def install_pdfplumber():
    """安裝 pdfplumber"""
    try:
        import pdfplumber
        return pdfplumber
    except ImportError:
        print("正在安裝 pdfplumber...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pdfplumber"])
        import pdfplumber
        return pdfplumber

def read_pdf_simple(pdf_path):
    """簡單讀取PDF內容"""
    import subprocess
    pdfplumber = install_pdfplumber()
    
    try:
        text_content = []
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages):
                text = page.extract_text()
                if text:
                    text_content.append(f"=== 第 {page_num + 1} 頁 ===\n{text}\n")
        return '\n'.join(text_content)
    except Exception as e:
        print(f"讀取失敗: {e}")
        return None

if __name__ == "__main__":
    if len(sys.argv) > 1:
        pdf_path = sys.argv[1]
        content = read_pdf_simple(pdf_path)
        if content:
            # 寫入檔案而非直接列印
            output_file = os.path.splitext(os.path.basename(pdf_path))[0] + "_extracted.txt"
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"內容已寫入: {output_file}")
    else:
        print("請提供PDF檔案路徑")
