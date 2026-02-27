try:
    from docx import Document
except ImportError:
    print("正在安裝 python-docx...")
    import subprocess
    import sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx"])
    from docx import Document

import os

def analyze_docx_simple():
    """簡化版Word文檔分析"""
    file_path = "c:\\教繩v.2\\教繩.docx"
    
    try:
        doc = Document(file_path)
        
        print("=" * 60)
        print("教繩.docx 文檔分析報告")
        print("=" * 60)
        
        # 基本統計
        print(f"總段落数: {len(doc.paragraphs)}")
        print(f"總表格数: {len(doc.tables)}")
        print()
        
        # 分類內容
        teaching_plans = []
        reflections = []
        ai_reports = []
        trick_lists = []
        others = []
        
        print("正在分析內容...")
        
        for para in doc.paragraphs:
            text = para.text.strip()
            if not text:
                continue
                
            # 根據內容特徵分類
            text_lower = text.lower()
            if any(keyword in text for keyword in ['教案', '教學目標', '課程設計', '活動安排', '教學計劃']):
                teaching_plans.append(text)
            elif any(keyword in text for keyword in ['反思', '心得', '問題', '改進', '檢討', '總結']):
                reflections.append(text)
            elif any(keyword in text for keyword in ['AI', '分析', '報告', '數據', '統計', '評估']):
                ai_reports.append(text)
            elif any(keyword in text for keyword in ['花式', '技巧', '動作', '難度', '等級', '跳繩']):
                trick_lists.append(text)
            else:
                others.append(text)
        
        print("\n[教案內容]")
        if teaching_plans:
            for i, item in enumerate(teaching_plans[:5]):
                print(f"  {i+1}. {item[:80]}...")
            if len(teaching_plans) > 5:
                print(f"  ... 還有 {len(teaching_plans) - 5} 項")
        else:
            print("  未發現明確的教案內容")
        
        print("\n[課後反思]")
        if reflections:
            for i, item in enumerate(reflections[:5]):
                print(f"  {i+1}. {item[:80]}...")
            if len(reflections) > 5:
                print(f"  ... 還有 {len(reflections) - 5} 項")
        else:
            print("  未發現明確的反思內容")
        
        print("\n[AI分析報告]")
        if ai_reports:
            for i, item in enumerate(ai_reports[:5]):
                print(f"  {i+1}. {item[:80]}...")
            if len(ai_reports) > 5:
                print(f"  ... 還有 {len(ai_reports) - 5} 項")
        else:
            print("  未發現明確的AI分析內容")
        
        print("\n[花式技巧表]")
        if trick_lists:
            for i, item in enumerate(trick_lists[:5]):
                print(f"  {i+1}. {item[:80]}...")
            if len(trick_lists) > 5:
                print(f"  ... 還有 {len(trick_lists) - 5} 項")
        else:
            print("  未發現明確的花式技巧內容")
        
        # 表格分析
        if doc.tables:
            print(f"\n[表格內容]")
            for i, table in enumerate(doc.tables):
                rows = len(table.rows)
                cols = len(table.rows[0].cells) if table.rows else 0
                print(f"  表格 {i+1}: {rows} 行 x {cols} 列")
        
        print("\n[統計摘要]")
        print(f"  教案相關: {len(teaching_plans)} 項")
        print(f"  課後反思: {len(reflections)} 項")
        print(f"  AI分析: {len(ai_reports)} 項")
        print(f"  花式技巧: {len(trick_lists)} 項")
        print(f"  其他內容: {len(others)} 項")
        
        return {
            'teaching_plans': teaching_plans,
            'reflections': reflections,
            'ai_reports': ai_reports,
            'trick_lists': trick_lists,
            'others': others,
            'tables': doc.tables
        }
        
    except Exception as e:
        print(f"分析失敗: {e}")
        return None

if __name__ == "__main__":
    analyze_docx_simple()
