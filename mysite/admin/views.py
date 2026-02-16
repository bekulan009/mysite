from mysite.database.models import UserProfile,Category,RefreshToken,Product,Review,ProductImage,SubCategory
from sqladmin import ModelView



class UserProfileAdmin(ModelView,model= UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]

class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.id, Category.__tablename__]

class ProductAdmin(ModelView,model=Product):
    column_list = [Product.product_name]

class ReviewsAdmin(ModelView,model=Review):
    column_list = [Review.__tablename__]

class ProductImageAdmin(ModelView,model=ProductImage):
    column_list = [ProductImage.__tablename__]

class SubCategoryAdmin(ModelView, model=SubCategory):
    column_list = [SubCategory.__tablename__]



