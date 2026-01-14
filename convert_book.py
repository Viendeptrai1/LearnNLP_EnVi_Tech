import pymupdf  # PyMuPDF (new import style)
import os

def pdf_to_markdown(pdf_path, output_dir):
    # Mở file PDF
    doc = pymupdf.open(pdf_path)
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    print(f"Đang xử lý {len(doc)} trang...")
    
    full_text = ""
    
    # Duyệt từng trang
    for page_num, page in enumerate(doc):
        text = page.get_text()
        
        # (Optional) Xử lý sơ bộ: Xóa số trang hoặc header nếu cần
        # Ở đây ta cứ lấy raw text trước
        full_text += f"\n\n## Page {page_num + 1}\n\n" + text

    # Lưu ra file Markdown
    output_path = os.path.join(output_dir, "jurafsky_book_full.md")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_text)
        
    print(f"Xong! File đã lưu tại: {output_path}")

# Chạy thử
if __name__ == "__main__":
    # Đường dẫn file PDF của bạn
    pdf_path = "/Users/kotori/LearnNLP_EnVi_Tech/references/ed3book.pdf" 
    output_dir = "/Users/kotori/LearnNLP_EnVi_Tech"
    pdf_to_markdown(pdf_path, output_dir)