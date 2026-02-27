import os
import re

def clean_text(text):
    """清理提取的文字內容"""
    # 移除null bytes和特殊字符
    cleaned = text.replace('\x00', '')
    # 移除多餘的空白行
    lines = cleaned.split('\n')
    cleaned_lines = []
    for line in lines:
        if line.strip() and len(line.strip()) > 3:
            cleaned_lines.append(line.strip())
    return '\n'.join(cleaned_lines)

def analyze_extracted_files():
    """分析提取的檔案內容"""
    files = [
        "新問題反思報告_規矩與訓練內容的節奏整合_BB班_修訂版.pdf_extracted.txt",
        "2026-01_課堂記錄_.pdf_extracted.txt", 
        "2025_08-12_Course_Attendance_Salary_Report .pdf_extracted.txt"
    ]
    
    report_content = []
    report_content.append("=" * 80)
    report_content.append("教繩課程分析報告")
    report_content.append("=" * 80)
    report_content.append("")
    
    for filename in files:
        filepath = os.path.join("c:\\教繩v.2", filename)
        if os.path.exists(filepath):
            print(f"正在分析: {filename}")
            
            try:
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                
                cleaned_content = clean_text(content)
                
                report_content.append(f"檔案: {filename}")
                report_content.append("-" * 60)
                
                # 提取關鍵資訊
                lines = cleaned_content.split('\n')
                
                # 尋找可能的標題或重要內容
                important_lines = []
                for i, line in enumerate(lines):
                    # 過濾掉明顯的PDF元數據
                    if any(keyword in line.lower() for keyword in ['obj', 'endobj', 'stream', 'endstream', 'xref', 'trailer']):
                        continue
                    
                    # 尋找有意義的中文內容
                    if re.search(r'[\u4e00-\u9fff]', line) and len(line) > 5:
                        important_lines.append(line)
                
                # 顯示前20行重要內容
                if important_lines:
                    report_content.append("主要內容摘要:")
                    for i, line in enumerate(important_lines[:20]):
                        report_content.append(f"  {i+1}. {line}")
                    
                    if len(important_lines) > 20:
                        report_content.append(f"  ... 還有 {len(important_lines) - 20} 行內容")
                else:
                    report_content.append("無法提取有意義的中文內容")
                
                report_content.append("")
                
            except Exception as e:
                report_content.append(f"讀取檔案時發生錯誤: {e}")
                report_content.append("")
    
    # 保存報告
    report_text = '\n'.join(report_content)
    
    with open("c:\\教繩v.2\\教繩課程分析報告.txt", "w", encoding="utf-8") as report_file:
        report_file.write(report_text)
    
    print("報告已生成: 教繩課程分析報告.txt")
    return report_text

if __name__ == "__main__":
    analyze_extracted_files()
