try:
    from docx import Document
except ImportError:
    import subprocess
    import sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx"])
    from docx import Document

def read_docx_direct():
    """直接讀取Word文檔內容"""
    try:
        doc = Document("c:\\教繩v.2\\教繩.docx")
        
        content_lines = []
        
        # 讀取所有段落
        for i, para in enumerate(doc.paragraphs):
            text = para.text.strip()
            if text:
                content_lines.append(f"Paragraph {i+1}: {text}")
        
        # 讀取表格
        for table_idx, table in enumerate(doc.tables):
            content_lines.append(f"\n=== Table {table_idx + 1} ===")
            for row_idx, row in enumerate(table.rows):
                row_text = []
                for cell in row.cells:
                    cell_text = cell.text.strip()
                    if cell_text:
                        row_text.append(cell_text)
                if row_text:
                    content_lines.append(f"Row {row_idx + 1}: {' | '.join(row_text)}")
        
        # 保存到文件
        with open("c:\\教繩v.2\\docx_content.txt", "w", encoding="utf-8") as f:
            for line in content_lines:
                f.write(line + "\n")
        
        print("Word文檔內容已保存到 docx_content.txt")
        print(f"總共找到 {len(doc.paragraphs)} 個段落和 {len(doc.tables)} 個表格")
        
        return content_lines
        
    except Exception as e:
        print(f"讀取失敗: {e}")
        return []

if __name__ == "__main__":
    read_docx_direct()
