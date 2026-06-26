
"""
1. Input
- Request: GET /books/low-stock
- Không sử dụng:
    + Path Parameter
    + Query Parameter
    + Request Body
- Dữ liệu đầu vào là danh sách books.

2. Output
Nếu có sách sắp hết hàng:
{
    "message": "Danh sách sách sắp hết hàng",
    "data": [...]
}

Nếu không có:
{
    "message": "Không có sách nào sắp hết hàng",
    "data": []
}

3. Điều kiện xác định sách sắp hết hàng
- quantity <= 5
- quantity phải tồn tại.
- quantity >= 0.
"""



"""
Giải pháp 1: Sử dụng vòng lặp for

Ưu điểm
- Dễ đọc.
- Dễ xử lý dữ liệu lỗi.
- Có thể dùng continue để bỏ qua dữ liệu không hợp lệ.

Nhược điểm
- Code dài hơn.


Giải pháp 2: List Comprehension

Ưu điểm
- Code ngắn.
- Pythonic.

Nhược điểm
- Khó đọc hơn.
- Khó xử lý nhiều điều kiện validate.
"""



"""
Tiêu chí

                    For Loop      List Comprehension

Độ dễ hiểu             Tốt               Khá

Độ ngắn gọn            Trung bình        Rất tốt

Xử lý bẫy dữ liệu      Rất tốt           Khó hơn

Dễ bảo trì             Tốt               Trung bình


=> Chọn giải pháp dùng vòng lặp for.

Lý do:
- Dễ đọc.
- Dễ mở rộng.
- Dễ validate dữ liệu.
- Phù hợp khi API cần nhiều điều kiện kiểm tra.
"""



"""
Bước 1:
Khởi tạo FastAPI.

Bước 2:
Khai báo danh sách books.

Bước 3:
Tạo endpoint GET /books/low-stock.

Bước 4:
Duyệt từng quyển sách.

Bước 5:
Nếu thiếu quantity thì bỏ qua.

Bước 6:
Nếu quantity âm thì bỏ qua.

Bước 7:
Nếu quantity <= 5 thì thêm vào danh sách kết quả.

Bước 8:
Nếu danh sách kết quả rỗng:
Trả về message "Không có sách nào sắp hết hàng".

Bước 9:
Ngược lại trả về danh sách sách sắp hết hàng.
"""



from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]


@app.get("/books/low-stock")
def get_low_stock_books():

    low_stock_books = []

    for book in books:

       
        if "quantity" not in book:
            continue

        quantity = book["quantity"]

        if quantity < 0:
            continue

       
        if quantity <= 5:
            low_stock_books.append(book)

    if len(low_stock_books) == 0:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }

