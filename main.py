from fastapi import FastAPI

from mysite.admin.setup import setup_admin
from mysite.api import user, category, subcategory , product, product_image, review, auth
import uvicorn
shop_app = FastAPI(title='beku shop')

shop_app.include_router(user.user_router)
shop_app.include_router(category.category_router)

shop_app.include_router(subcategory.subcategory_router)

shop_app.include_router(product.product_router)
shop_app.include_router(product_image.profuct_image_router)
shop_app.include_router(review.review_router)
shop_app.include_router(auth.auth_router)
setup_admin(shop_app)
if __name__ == '__main__':
    uvicorn.run(shop_app, host='127.0.0.1', port=8001)