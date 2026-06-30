from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

# Input bài toán là gì?product_id
# Output thành công trả về kết quả gì? dict
# Output thất bại trả về kết quả gì? 404 , 400
# Đề xuất tối thiểu 2 giải pháp
# Giải pháp 1: Duyệt list
# Duyệt danh sách products để tìm sản phẩm theo product_id.
# Nếu không tìm thấy → báo lỗi 404.
# Duyệt lại danh sách để kiểm tra code có bị trùng với sản phẩm khác không.
# Kiểm tra name, price, stock.
# Dùng update() hoặc gán từng giá trị để cập nhật.
# Ưu điểm: Đơn giản, dễ hiểu
# Nhược điểm: Tìm kiếm chậm 
# Giải pháp 2: Dùng dict
# Nếu None → báo lỗi.
# Kiểm tra code trùng.
# Cập nhật dữ liệu.
# Ưu điểm: Nhanh
# Nhược điểm: Tốn bộ nhớ

class ProductUpdate(BaseModel):
    code: str
    name: str
    price: float
    stock: int


@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductUpdate):

    current = None

    for p in products:
        if p["id"] == product_id:
            current = p
            break

    if current is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    for i in products:
        if i["code"] == product.code and i["id"] != product_id:
            raise HTTPException(
                status_code=400,
                detail="Product code already exists"
            )

    if product.name.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Product name cannot be empty"
        )

    if product.price <= 0:
        raise HTTPException(
            status_code=400,
            detail="Price must be greater than 0"
        )

    if product.stock < 0:
        raise HTTPException(
            status_code=400,
            detail="Stock must be greater than or equal to 0"
        )

    current["code"] = product.code
    current["name"] = product.name
    current["price"] = product.price
    current["stock"] = product.stock
    return current