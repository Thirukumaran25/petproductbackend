from django.contrib import admin
from .models import *

# Register your models here.

@admin.register(Logo)
class LogoAdmin(admin.ModelAdmin):
    list_display = ('logo',)


@admin.register(DogProduct)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['productname', 'brand','price','sizeinKG']
    list_filter = ['productname', 'brand']
    search_fields = ['productname', 'brand',]

@admin.register(CatProduct)
class CatProjectAdmin(admin.ModelAdmin):
    list_display = ['productname', 'brand','price','sizeinKG']
    list_filter = ['productname', 'brand']
    search_fields = ['productname', 'brand',]

@admin.register(SmallpetProduct)
class SmallpetProjectAdmin(admin.ModelAdmin):
    list_display = ['productname', 'brand','price','sizeinKG']
    list_filter = ['productname', 'brand']
    search_fields = ['productname', 'brand',]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "email", "total", "created_at")
    search_fields = ("first_name", "last_name", "email")

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "total_items", "total_price", "created_at")
    search_fields = ("user_email", "user_username")
    readonly_fields = ("created_at", "updated_at")

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ("id", "cart", "product", "quantity", "total_price", "added_at")
    search_fields = ("cart_useremail", "product_productname")
    readonly_fields = ("added_at", "updated_at")

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "phone", "city", "state", "created_at")
    search_fields = ("user_email", "userfirst_name", "user_last_name", "phone", "city")
    readonly_fields = ("created_at", "updated_at")


@admin.register(HomeBanner)
class HomeBannerAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("title",)


@admin.register(HomeCategory)
class HomeCategoryAdmin(admin.ModelAdmin):
    list_display = ("title", "display_order", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("title",)

@admin.register(HomeSection)
class HomeSectionAdmin(admin.ModelAdmin):
    list_display = ("title", "display_order", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("title",)
    filter_horizontal = ("products",)

@admin.register(HomeService)
class HomeServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "display_order", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("title",)


#about admin

@admin.register(AboutBanner)
class AboutBannerAdmin(admin.ModelAdmin):
    list_display = ( "is_active", "created_at")
    list_filter = ("is_active",)


@admin.register(AboutCategory)
class AboutCategoryAdmin(admin.ModelAdmin):
    list_display = ("title", "display_order", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("title",)


#Consult admin

@admin.register(ConsultBanner)
class ConsultBannerAdmin(admin.ModelAdmin):
    list_display = ( "is_active", "created_at")
    list_filter = ("is_active",)


@admin.register(ConsultCategory)
class ConsultCategoryAdmin(admin.ModelAdmin):
    list_display = ("title", "display_order", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("title",)


@admin.register(VetDoctor)
class VetDoctorAdmin(admin.ModelAdmin):
    list_display = ("name", "speciality", "experience_years", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "speciality")