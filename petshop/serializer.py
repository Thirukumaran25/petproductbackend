from rest_framework import serializers
from .models import *


#home
class LogoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Logo
        fields = ['id', 'logo']

class HomeBannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeBanner
        fields = ['id', 'title', 'image', 'is_active']

class HomeCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeCategory
        fields = ['id', 'title', 'image', 'display_order', 'is_active']

class HomeSectionProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = DogProduct
        fields = ['id', 'productname', 'price', 'ratings', 'image1']

class HomeSectionSerializer(serializers.ModelSerializer):
    products = HomeSectionProductSerializer(many=True, read_only=True)
    class Meta:
        model = HomeSection
        fields = ['id', 'title', 'subtitle', 'banner_image', 'products']

class HomeServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeService
        fields = ['id', 'title', 'description', 'image', 'display_order', 'is_active']

class VetDoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = VetDoctor
        fields = ['id', 'name', 'speciality', 'experience_years', 'qualification', 'image', 'display_order', 'is_active']

        

class DogProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=DogProduct
        fields=[
            'id','image1','image2','image3','image4','image5',
            'productname','brand','productdetail','listdeatil','importername',
            'address','manufactured','price','ratings','sizeinKG',
            'descriptiontitle1','descriptiondetail1',
            'descriptiontitle2','descriptiondetail2',
            'descriptiontitle3','descriptiondetail3',
            'descriptiontitle4','descriptiondetail4',
            'descriptiontitle5','descriptiondetail5',
        ]

class CatProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=CatProduct
        fields=[
            'id','image1','image2','image3','image4','image5',
            'productname','brand','productdetail','listdeatil','importername',
            'address','manufactured','price','ratings','sizeinKG',
            'descriptiontitle1','descriptiondetail1',
            'descriptiontitle2','descriptiondetail2',
            'descriptiontitle3','descriptiondetail3',
            'descriptiontitle4','descriptiondetail4',
            'descriptiontitle5','descriptiondetail5',
        ]

class SmallpetProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=SmallpetProduct
        fields=[
            'id','image1','image2','image3','image4','image5',
            'productname','brand','productdetail','listdeatil','importername',
            'address','manufactured','price','ratings','sizeinKG',
            'descriptiontitle1','descriptiondetail1',
            'descriptiontitle2','descriptiondetail2',
            'descriptiontitle3','descriptiondetail3',
            'descriptiontitle4','descriptiondetail4',
            'descriptiontitle5','descriptiondetail5',
        ]


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model=Order
        fields='__all__'


class CartItemSerializer(serializers.ModelSerializer):
    product = DogProductSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True)
    total_price = serializers.ReadOnlyField()

    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_id', 'quantity', 'total_price', 'added_at', 'updated_at']


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    total_items = serializers.ReadOnlyField()
    total_price = serializers.ReadOnlyField()

    class Meta:
        model = Cart
        fields = ['id', 'items', 'total_items', 'total_price', 'created_at', 'updated_at']


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['phone', 'country', 'address', 'address2', 'city', 'state', 'pincode', 'created_at', 'updated_at']


#about section

class AboutBannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutBanner
        fields = ['id', 'image', 'is_active']

class AboutCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutCategory
        fields = ['id', 'title', 'image', 'display_order', 'is_active']


#about section

class ConsultBannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsultBanner
        fields = ['id', 'image', 'is_active']

class ConsultCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsultCategory
        fields = ['id', 'title', 'image', 'display_order', 'is_active']