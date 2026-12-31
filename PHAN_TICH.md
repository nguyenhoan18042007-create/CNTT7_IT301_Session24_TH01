# Co.opmart — Bản tham khảo có sử dụng AI

Chạy python main.py bằng Python 3.10 trở lên. Chạy python kiem_tra.py để kiểm tra.

## Thao tác và luồng xử lý
Khởi tạo danh sách 5 dòng và tập số tiền một lần. In menu, đọc lựa chọn, thực hiện rồi quay lại menu. Lựa chọn ngoài 1–5 hoặc dữ liệu sai được báo lỗi và cho nhập lại.

|Phím|Đầu vào và kết quả|
|---|---|
|1|In từng số tiền, điểm kỳ vọng và số dòng theo thứ tự nhập.|
|2|Nhập hai số nguyên, tiền 0–100.000.000 và điểm 0–20.000. Kiểm tra định dạng và trùng trước khi thêm. In số thứ tự và dòng mới. Sai thì giữ nguyên bảng.|
|3, 4|Chạy lần lượt từng dòng trên bản đang chạy hoặc bản mới. In kỳ vọng, thực tế, trạng thái, tổng số đạt và số tiền sai đầu tiên nếu có.|
|5|In số dòng rồi kết thúc.|

## Chạy tay và chọn dữ liệu biên

|Tiền (đ)|Kỳ vọng và v1|v2|Vị trí|
|---:|---:|---:|---|
|0|0|ValueError|Nhỏ nhất|
|9.999|0|0|Dưới mốc một điểm|
|10.000|1|1|Đúng mốc|
|10.001|1|1|Trên mốc|
|499.999|49|49|Dưới mốc nhân đôi|
|500.000|100|50|Đúng mốc nhân đôi|
|500.001|100|100|Trên mốc nhân đôi|

v2 từ chối cả 0 vì dùng <= 0 và bỏ qua 500.000 vì dùng > thay cho >=. Bỏ dòng 0 khỏi bảng ban đầu khiến v2 đạt 4/4. Thêm 500000 100 vào bảng ban đầu khiến v2 đạt 4/6. Dòng 10000 2 nếu kiểm tra riêng sẽ sai cả với v1 vì kỳ vọng đúng là 1.

## Độ tin cậy và chi phí
Bắt ngoại lệ trong từng vòng để ghi tên lỗi và tiếp tục. Dùng None để phân biệt chưa có lỗi với hóa đơn sai 0đ. Chuẩn hóa 500.000 và 500000 thành một số nguyên. Tập amounts tốn O(n) bộ nhớ, tra trùng trung bình O(1) thay vì O(n) khi duyệt danh sách. Với hàm tính điểm O(1), chạy bảng mất O(n) thời gian và O(n) bộ nhớ kết quả. Tổng kết mất O(n) thời gian, O(1) bộ nhớ phụ.
