# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1\. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :---- | :---- | :---- | :---- |
| 1 | danh sách đơn hàn | danh sách đơn theo thứ tự, tổng số tiền, tổng số đơn | in tổng 0 đơn và 0 đ |
| 2 | mã đơn, người nhận, quận, tiền thu  | thêm đơn thành công vào cuối danh sách |  `ValueError`  |
| 3 | mã đơn cần tìm, danh sách đơn | Đơn hàng or . Số lần so sánh mã | None |
| 4 | danh sách đơn, tên quận | số đơn thuộc quận | None |
| Menu |  |  |  |

## 2\. Luồng chương trình

1\. Khởi tạo danh sách bằng make\_orders().   
2\. Hiển thị menu.   
3\. Nhận lựa chọn.   
4\. Nếu lựa chọn không hợp lệ, in thông báo và hỏi lại.   
5\. Nếu chọn 1, hiển thị danh sách và tổng tiền.   
6\. Nếu chọn 2, nhập dữ liệu và thêm đơn.   
7\. Nếu chọn 3, tra cứu và đếm số lần so sánh.   
8\. Nếu chọn 4, đếm đơn theo quận.  
 9\. Nếu chọn 5, in lời chào và kết thúc.

## 3\. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
| :---- | :---- | :---- |
| Mã ở đầu | GH1001 | 1 |
| Mã ở cuối | GH1005 | 5 |
| Mã không có | GH9999 | 5 |

## tốt nhất: 1

xấu nhật: n  
danh sách rỗng: 0

## 4\. Big-O

| Chức năng | Big-O thời gian | Lý do |
| :---- | :---- | :---- |
| xem danh sách và tổng tiền | O(n) |  |

