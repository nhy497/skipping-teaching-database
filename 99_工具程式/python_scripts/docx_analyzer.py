try:
    from docx import Document
except ImportError:
    print("正在安裝 python-docx...")
    import subprocess
    import sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx"])
    from docx import Document

import os

def analyze_docx_file():
    """分析Word文檔結構和內容"""
    file_path = "c:\\教繩v.2\\教繩.docx"
    
    try:
        doc = Document(file_path)
        
        # 收集所有段落
        paragraphs = []
        for i, para in enumerate(doc.paragraphs):
            if para.text.strip():
                paragraphs.append({
                    'index': i,
                    'text': para.text.strip(),
                    'style': para.style.name if para.style else 'Normal'
                })
        
        # 收集所有表格
        tables = []
        for i, table in enumerate(doc.tables):
            table_data = []
            for row in table.rows:
                row_data = []
                for cell in row.cells:
                    row_data.append(cell.text.strip())
                table_data.append(row_data)
            tables.append({
                'index': i,
                'data': table_data
            })
        
        # 分析文檔結構
        analysis = {
            'total_paragraphs': len(paragraphs),
            'total_tables': len(tables),
            'paragraphs': paragraphs,
            'tables': tables
        }
        
        return analysis
        
    except Exception as e:
        print(f"讀取Word文檔時發生錯誤: {e}")
        return None

def generate_analysis_report(analysis):
    """生成分析報告"""
    if not analysis:
        return "無法分析文檔"
    
    report = []
    report.append("=" * 80)
    report.append("教繩.docx 文檔分析報告")
    report.append("=" * 80)
    report.append("")
    
    # 基本統計
    report.append("📊 基本統計:")
    report.append(f"  總段落数: {analysis['total_paragraphs']}")
    report.append(f"  總表格数: {analysis['total_tables']}")
    report.append("")
    
    # 分類內容
    teaching_plans = []
    reflections = []
    ai_reports = []
    trick_lists = []
    others = []
    
    for para in analysis['paragraphs']:
        text = para['text']
        
        # 根據內容特徵分類
        if any(keyword in text for keyword in ['教案', '教學目標', '課程設計', '活動安排']):
            teaching_plans.append(text)
        elif any(keyword in text for keyword in ['反思', '心得', '問題', '改進', '檢討']):
            reflections.append(text)
        elif any(keyword in text for keyword in ['AI', '分析', '報告', '數據', '統計']):
            ai_reports.append(text)
        elif any(keyword in text for keyword in ['花式', '技巧', '動作', '難度', '等級']):
            trick_lists.append(text)
        else:
            others.append(text)
    
    # 教案分析
    report.append("🎯 教案內容:")
    if teaching_plans:
        for i, item in enumerate(teaching_plans[:10]):  # 只顯示前10個
            report.append(f"  {i+1}. {item[:100]}...")
        if len(teaching_plans) > 10:
            report.append(f"  ... 還有 {len(teaching_plans) - 10} 項教案內容")
    else:
        report.append("  未發現明確的教案內容")
    report.append("")
    
    # 課後反思
    report.append("💭 課後反思:")
    if reflections:
        for i, item in enumerate(reflections[:10]):
            report.append(f"  {i+1}. {item[:100]}...")
        if len(reflections) > 10:
            report.append(f"  ... 還有 {len(reflections) - 10} 項反思內容")
    else:
        report.append("  未發現明確的反思內容")
    report.append("")
    
    # AI分析報告
    report.append("🤖 AI分析報告:")
    if ai_reports:
        for i, item in enumerate(ai_reports[:10]):
            report.append(f"  {i+1}. {item[:100]}...")
        if len(ai_reports) > 10:
            report.append(f"  ... 還有 {len(ai_reports) - 10} 項AI分析內容")
    else:
        report.append("  未發現明確的AI分析內容")
    report.append("")
    
    # 花式表
    report.append("🏸 花式技巧表:")
    if trick_lists:
        for i, item in enumerate(trick_lists[:10]):
            report.append(f"  {i+1}. {item[:100]}...")
        if len(trick_lists) > 10:
            report.append(f"  ... 還有 {len(trick_lists) - 10} 項技巧內容")
    else:
        report.append("  未發現明確的花式技巧內容")
    report.append("")
    
    # 表格分析
    if analysis['tables']:
        report.append("📋 表格內容:")
        for i, table in enumerate(analysis['tables']):
            report.append(f"  表格 {i+1}: {len(table['data'])} 行 x {len(table['data'][0]) if table['data'] else 0} 列")
            if table['data']:
                report.append(f"    標題行: {table['data'][0][:3]}...")  # 顯示前3個標題
        report.append("")
    
    # 其他內容
    report.append("📄 其他內容:")
    if others:
        for i, item in enumerate(others[:10]):
            report.append(f"  {i+1}. {item[:100]}...")
        if len(others) > 10:
            report.append(f"  ... 還有 {len(others) - 10} 項其他內容")
    report.append("")
    
    # 統計摘要
    report.append("📈 內容分類統計:")
    report.append(f"  教案相關: {len(teaching_plans)} 項")
    report.append(f"  課後反思: {len(reflections)} 項")
    report.append(f"  AI分析: {len(ai_reports)} 項")
    report.append(f"  花式技巧: {len(trick_lists)} 項")
    report.append(f"  其他內容: {len(others)} 項")
    
    return '\n'.join(report)

if __name__ == "__main__":
    print("正在分析教繩.docx...")
    analysis = analyze_docx_file()
    
    if analysis:
        report = generate_analysis_report(analysis)
        print(report)
        
        # 保存報告
        with open("c:\\教繩v.2\\docx_分析報告.txt", "w", encoding="utf-8") as f:
            f.write(report)
        
        print("\n✅ 分析報告已保存到 docx_分析報告.txt")
    else:
        print("❌ 分析失敗")
