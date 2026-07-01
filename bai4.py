# câu 1:
# Input bài toán là gì?
# - API: PUT /products/{product_id}
# - Path Parameter: product_id
# - Request Body:
#   + code
#   + name
#   + price
#   + stock

# câu 2:
# Output thành công trả về kết quả gì?
# - Trả về thông tin sản phẩm sau khi cập nhật

# Output thất bại trả về kết quả gì?
# - Product not found
# - Product code already exists
# - Name không được rỗng
# - Price phải lớn hơn 0
# - Stock phải lớn hơn hoặc bằng 0

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class ProductUpdate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductUpdate):

    target = None

    for p in products:
        if p["id"] == product_id:
            target = p
            break

    if target is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    for p in products:
        if p["id"] != product_id and p["code"] == product.code:
            raise HTTPException(
                status_code=400,
                detail="Product code already exists"
            )

    if product.name.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Name cannot be empty"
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

    target["code"] = product.code
    target["name"] = product.name
    target["price"] = product.price
    target["stock"] = product.stock

    return {
        "message": "Update product successfully",
        "data": target
    }