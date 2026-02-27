import os
import subprocess
import sys

def install_and_import_pdfplumber():
    """安裝並導入pdfplumber"""
    try:
        import pdfplumber
        return pdfplumber
    except ImportError:
        print("正在安裝 pdfplumber...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pdfplumber"])
        import pdfplumber
        return pdfplumber

def extract_text_with_pdfplumber(pdf_path):
    """使用pdfplumber提取PDF文字"""
    pdfplumber = install_and_import_pdfplumber()
    
    try:
        text_content = []
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages):
                print(f"正在處理第 {page_num + 1} 頁...")
                text = page.extract_text()
                if text:
                    text_content.append(f"=== 第 {page_num + 1} 頁 ===\n{text}\n")
        
        return '\n'.join(text_content)
    except Exception as e:
        print(f"pdfplumber 提取失敗: {e}")
        return None

def extract_text_with_pdftotext(pdf_path):
    """嘗試使用pdftotext命令行工具"""
    try:
        import tempfile
        import os
        
        with tempfile.NamedTemporaryFile(suffix='.txt', delete=False, encoding='utf-8') as tmp_file:
            tmp_path = tmp_file.name
        
        # 嘗試使用pdftotext
        result = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf_path, tmp_path], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            with open(tmp_path, 'r', encoding='utf-8') as f:
                return f.read()
        else:
            print(f"pdftotext 失敗: {result.stderr}")
            return None
            
    except Exception as e:
        print(f"pdftotext 方法失敗: {e}")
        return None
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)

def analyze_pdf_files():
    """分析PDF檔案"""
    files = [
        ("新問題反思報告_規矩與訓練內容的節奏整合_BB班_修訂版.pdf", "BB班問題反思報告"),
        ("2026-01_課堂記錄_.pdf", "2026年1月課堂記錄"),
        ("2025_08-12_Course_Attendance_Salary_Report .pdf", "課程出席薪資報告")
    ]
    
    report = []
    report.append("=" * 80)
    report.append("教繩課程專業分析報告")
    report.append("=" * 80)
    report.append("")
    
    for filename, description in files:
        filepath = os.path.join("c:\\教繩v.2", filename)
        
        if not os.path.exists(filepath):
            report.append(f"❌ 檔案不存在: {filename}")
            continue
            
        report.append(f"📄 {description}")
        report.append(f"檔案: {filename}")
        report.append("-" * 60)
        
        # 方法1: 使用pdfplumber
        print(f"正在使用pdfplumber提取: {filename}")
        text = extract_text_with_pdfplumber(filepath)
        
        # 如果pdfplumber失敗，嘗試pdftotext
        if not text:
            print(f"pdfplumber失敗，嘗試pdftotext: {filename}")
            text = extract_text_with_pdftotext(filepath)
        
        if text:
            # 分析提取的文字
            lines = text.split('\n')
            meaningful_lines = []
            
            for line in lines:
                line = line.strip()
                # 過濾有意義的內容
                if len(line) > 2 and not line.startswith('===') and not line.startswith('<</'):
                    # 檢查是否包含中文或英文內容
                    if any('\u4e00' <= char <= '\u9fff' for char in line) or \
                       any('a' <= char.lower() <= 'z' for char in line):
                        meaningful_lines.append(line)
            
            if meaningful_lines:
                report.append("📋 主要內容:")
                for i, line in enumerate(meaningful_lines[:30]):  # 顯示前30行
                    report.append(f"   {i+1:2d}. {line}")
                
                if len(meaningful_lines) > 30:
                    report.append(f"   ... 還有 {len(meaningful_lines) - 30} 行內容")
            else:
                report.append("⚠️  無法提取有意義的文字內容")
        else:
            report.append("❌ 文字提取失敗")
        
        report.append("")
    
    # 保存報告
    report_text = '\n'.join(report)
    
    with open("c:\\教繩v.2\\教繩課程專業分析報告.txt", "w", encoding="utf-8") as f:
        f.write(report_text)
    
    print("\n✅ 專業分析報告已生成: 教繩課程專業分析報告.txt")
    return report_text

if __name__ == "__main__":
    analyze_pdf_files()
