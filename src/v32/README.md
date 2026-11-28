# Dựng bản luận văn 3.2 (cấu trúc 7 chương)

Bản 3.2 được tạo từ bản 3.1 mà tác giả đã chỉnh trong Word (`ChuThaiNguyen_LuanVan_v3.1.docx`), bằng cách sửa trực tiếp XML của tệp docx. Nội dung phân tích và số liệu không đổi; chỉ cấu trúc, đánh số và phần viết mới thay đổi.

| Tệp | Vai trò |
| --- | --- |
| `v32.py` | Sắp lại 7 chương, đổi số mục/bảng/hình và mọi tham chiếu chéo, chèn nội dung mới, danh mục APA, mục lục, danh sách hình/bảng, đánh số trang phụ lục A1…An |
| `content.py` | Toàn bộ đoạn văn, bảng và tài liệu tham khảo viết mới ở bản 3.2 |
| `dx.py` | Hàm sửa docx ở mức ký tự, giữ nguyên định dạng |
| `pages.py` | Tính số trang của tiêu đề và chú thích từ PDF dựng bằng LibreOffice |
| `validate.py` | Kiểm tra thứ tự phần tử XML, bookmark, trường |
| `update_guide.py` | Đổi số mục trong tài liệu bảo vệ `HuongDan_BaoVe/` theo bản 3.2 |

Chạy hai lượt (lượt 1 lấy số trang, lượt 2 ghi số trang):

```bash
python src/v32/v32.py ChuThaiNguyen_LuanVan_v3.1.docx pass1.docx
soffice --headless --convert-to pdf pass1.docx
python src/v32/pages.py pass1.pdf pass1.docx.targets.json pages.json
python src/v32/v32.py ChuThaiNguyen_LuanVan_v3.1.docx ChuThaiNguyen_LuanVan_v3.2.docx pages.json
```

Số trang do LibreOffice tính có thể lệch vài trang so với Word; tệp bật cập nhật trường khi mở nên Word sẽ tính lại mục lục và danh sách hình/bảng. Mục lục phần phụ lục và các bảng phụ lục ghi số trang dạng A1, B1, C1 cố định vì mỗi phụ lục bắt đầu lại từ trang 1.
