from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *


router = DefaultRouter()
router.register(r'dogproduct',DogProductViewSet)
router.register(r'catproduct',CatProductViewSet)
router.register(r'smallpetproduct',SmallpetProductViewSet)
router.register(r'orders', OrderViewSet )
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'user-profile', UserProfileViewSet, basename='user-profile')
router.register(r'logo', LogoViewSet, basename='logo')
router.register(r'homebanners', HomeBannerViewSet, basename='homebanners')
router.register(r'homecategories', HomeCategoryViewSet, basename='homecategories')
router.register(r'aboutbanners', AboutBannerViewSet, basename='aboutbanners')
router.register(r'aboutcategories', AboutCategoryViewSet, basename='aboutcategories')
router.register(r'consultbanners', ConsultBannerViewSet, basename='consultbanners')
router.register(r'consultcategories', ConsultCategoryViewSet, basename='consultcategories')
router.register(r'homesections', HomeSectionViewSet, basename='homesections')
router.register(r'homeservices', HomeServiceViewSet, basename='homeservices')
router.register(r'vetdoctors', VetDoctorViewSet, basename='vetdoctors')



urlpatterns = [
    path('api/', include(router.urls)),
    path('api/register/', RegisterView.as_view(), name='register'),
    path('api/check-user/', CheckUserView.as_view(), name='check-user'),
    path('api/login/', LoginView.as_view(), name='login'),
]