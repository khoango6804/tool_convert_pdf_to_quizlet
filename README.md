# PDF to Quizlet Converter

Bộ công cụ chuyển đổi PDF sang định dạng Quizlet và xử lý file văn bản Q&A.

## Tính năng chính

### 1. Chuyển đổi PDF sang DOCX
- **OCR PDF → DOCX**: Sử dụng Tesseract OCR để nhận dạng văn bản tiếng Việt và xuất DOCX
- **PDF → DOCX (giữ layout)**: Chuyển đổi PDF sang DOCX giữ nguyên định dạng
- **PDF → DOCX (hình ảnh)**: Chuyển đổi PDF thành DOCX với mỗi trang là hình ảnh (không mất chữ)

### 2. Xử lý file văn bản Q&A
- **Làm sạch nội dung**: Xóa header, footer, link Quizlet, đếm trang
- **Định dạng đáp án**: Thụt tab cho các đáp án độc lập (A, B, C, D, AB, ABC...)
- **Chèn phân cách**: Thêm dấu "=" sau mỗi câu hỏi
- **Hỗ trợ tiếng Việt**: Lưu file UTF-8 BOM để hiển thị đúng

## Cài đặt

### Yêu cầu hệ thống
- Python 3.7+
- Windows (đã test trên Windows 10/11)
- Tesseract OCR (để sử dụng tính năng OCR)

### Cài đặt dependencies
```bash
# Tạo virtual environment
python -m venv .venv

# Kích hoạt virtual environment (Windows)
.\.venv\Scripts\activate

# Cài đặt packages
pip install -r requirements.txt
```

### Cài đặt Tesseract OCR
1. Tải Tesseract từ: https://github.com/UB-Mannheim/tesseract/wiki
2. Cài đặt với ngôn ngữ Vietnamese
3. Đường dẫn mặc định: `C:\Program Files\Tesseract-OCR\tesseract.exe`

## Sử dụng

### 1. Xử lý file văn bản Q&A (Khuyến nghị)

**File chính: `format_mln.py`**
```bash
# Xử lý file mặc định (mln.txt)
py -3 format_mln.py

# Xử lý file khác
py -3 format_mln.py hcm.txt
```

**Tác dụng:**
- Xóa các dòng rác (header, footer, link Quizlet, đếm trang)
- Thụt tab cho đáp án độc lập (A, B, C, D, AB, ABC...)
- Chèn dấu "=" sau mỗi câu hỏi
- Lưu file UTF-8 BOM

### 2. Chỉ làm sạch nội dung

**File: `clean_generic.py`**
```bash
# Làm sạch file mặc định (hcm.txt)
py -3 clean_generic.py

# Làm sạch file khác
py -3 clean_generic.py mln.txt
```

**Tác dụng:**
- Xóa header, footer, link Quizlet
- Xóa đếm trang, timestamp
- Xóa các dòng thông tin không cần thiết

### 3. Chuyển đổi PDF (Nếu cần)

**OCR PDF → DOCX:**
```bash
# Cần cài Tesseract OCR trước
py -3 ocr_pdf_to_docx.py file1.pdf file2.pdf
```

**PDF → DOCX (giữ layout):**
```bash
py -3 pdf_to_docx_preserve.py file.pdf
```

**PDF → DOCX (hình ảnh):**
```bash
py -3 pdf_to_docx_images.py file.pdf
```

## Cấu trúc file

```
tool_convert_pdf_to_quizlet/
├── format_mln.py          # Script chính - xử lý Q&A
├── clean_generic.py       # Làm sạch nội dung
├── write_utf8_bom.py      # Chuyển đổi encoding
├── insert_separators.py   # Chèn dấu phân cách
├── clean_mln.py          # Xử lý MLN cụ thể
├── clean_mln.ps1         # PowerShell script
├── fix_answers_indent.py  # Thụt tab đáp án
├── requirements.txt       # Dependencies
├── README.md             # Hướng dẫn này
└── .env                  # API key Gemini (nếu dùng)
```

## Ví dụ sử dụng

### Input (trước khi xử lý):
```
HCM202 - Chuẩn từ đề nhung Hoàng
24 người học từ NHUNG HOÀNG SOURCE
Thuật ngữ trong học phần này (641)
5.0 (271 đánh giá)

Theo Hồ Chí Minh, "Muốn xây dựng chủ nghĩa xã hội, trước hết cần có
a. con người xã hội chủ nghĩa
b. khoa học xã hội tiên tiến
c. công nông nghiệp hiện đại
d. nền kinh tế phát triển
a
```

### Output (sau khi xử lý):
```
Theo Hồ Chí Minh, "Muốn xây dựng chủ nghĩa xã hội, trước hết cần có
a. con người xã hội chủ nghĩa
b. khoa học xã hội tiên tiến
c. công nông nghiệp hiện đại
d. nền kinh tế phát triển
	a
=
```

## Tùy chỉnh

### Thêm pattern xóa nội dung
Chỉnh sửa `clean_generic.py`:
```python
NOISE_PATTERNS = [
    # Thêm pattern mới
    re.compile(r"pattern_cần_xóa", re.I),
]
```

### Thay đổi ký tự phân cách
Chỉnh sửa `format_mln.py`:
```python
# Thay "=" thành ký tự khác
out.append("=")  # Đổi thành "---", "***", etc.
```

### Thay đổi tần suất chèn phân cách
Chỉnh sửa logic trong `format_mln.py` để chèn sau N câu thay vì mỗi câu.

## Lưu ý

1. **Encoding**: Tất cả file được lưu UTF-8 BOM để hiển thị tiếng Việt đúng
2. **Backup**: Nên backup file gốc trước khi xử lý
3. **Tesseract**: Cần cài Tesseract OCR để sử dụng tính năng OCR
4. **Performance**: File lớn (>10MB) có thể mất vài phút để xử lý

## Troubleshooting

### Lỗi encoding
```bash
py -3 write_utf8_bom.py
```

### Lỗi Tesseract
Kiểm tra đường dẫn Tesseract trong script hoặc cài đặt lại.

### File không thay đổi
Kiểm tra quyền ghi file và đảm bảo file không bị mở trong editor khác.

## License

MIT License - Sử dụng tự do cho mục đích học tập và nghiên cứu.
