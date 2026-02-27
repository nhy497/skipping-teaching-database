---
trigger: always_on
---
# 非Markdown檔案讀取規則

## 🎯 專門職責
專門處理 PDF、Word、Excel 等非 Markdown 檔案的讀取操作

## 🐍 Python工具使用
### 可用腳本位置
- **99_工具程式/python_scripts/direct_docx_reader.py** - 直接讀取Word文件
- **99_工具程式/python_scripts/docx_analyzer.py** - 分析Word文件内容

### 支援的檔案格式
- 📄 **PDF檔案**: 使用適當的PDF讀取工具
- 📝 **Word檔案**: 使用python-docx或相關工具
- 📊 **Excel檔案**: 使用pandas或openpyxl
- 📋 **其他格式**: 根據需要選擇合適工具

## ⚡ 執行流程
1. **識別檔案類型**: 確認非Markdown格式
2. **選擇工具**: 根據檔案類型選擇Python工具
3. **執行讀取**: 使用bash執行Python腳本
4. **呈現結果**: 將内容轉換為可讀格式

## � 與其他規則的協調
- 讀取前必須確認檔案不是原始文件（遵循 original-file.md）
- 僅進行讀取操作，不修改檔案（遵循 file-create.md）
- 所有回應使用繁體中文
- 如需轉換或分析，必須用戶明確要求
