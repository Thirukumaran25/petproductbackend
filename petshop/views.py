from django.shortcuts import render,get_object_or_404

# Create your views here.
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from django.db import transaction
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .models import *
from .serializer import *


#home
class LogoViewSet(viewsets.ModelViewSet):
    queryset = Logo.objects.all()
    serializer_class = LogoSerializer
    permission_classes = [AllowAny]

class HomeBannerViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeBanner.objects.filter(is_active=True)
    serializer_class = HomeBannerSerializer
    permission_classes = [AllowAny]

class HomeCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeCategory.objects.filter(is_active=True)
    serializer_class = HomeCategorySerializer
    permission_classes = [AllowAny]

class HomeSectionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeSection.objects.filter(is_active=True)
    serializer_class = HomeSectionSerializer
    permission_classes = [AllowAny]

class HomeServiceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeService.objects.filter(is_active=True)
    serializer_class = HomeServiceSerializer
    permission_classes = [AllowAny]

class VetDoctorViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = VetDoctor.objects.filter(is_active=True)
    serializer_class = VetDoctorSerializer
    permission_classes = [AllowAny]



class DogProductViewSet(viewsets.ModelViewSet):
    queryset = DogProduct.objects.all()
    serializer_class = DogProductSerializer
    permission_classes=[AllowAny]

class CatProductViewSet(viewsets.ModelViewSet):
    queryset = CatProduct.objects.all()
    serializer_class = CatProductSerializer
    permission_classes=[AllowAny]

class SmallpetProductViewSet(viewsets.ModelViewSet):
    queryset = SmallpetProduct.objects.all()
    serializer_class = SmallpetProductSerializer
    permission_classes=[AllowAny]


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [AllowAny]


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        first_name = request.data.get('first_name', '')
        last_name = request.data.get('last_name', '')
        email = request.data.get('email')
        password = request.data.get('password')
        if not email or not password:
            return Response({'detail': 'Email and password required'}, status=status.HTTP_400_BAD_REQUEST)
        if User.objects.filter(username=email).exists():
            return Response({'detail': 'User already exists'}, status=status.HTTP_400_BAD_REQUEST)
        user = User.objects.create_user(username=email, email=email, password=password, first_name=first_name, last_name=last_name)
        refresh = RefreshToken.for_user(user)
        # Send welcome email (best-effort)
        try:
            send_mail(
                'Welcome to PetPalooza',
                'Welcome to our PetPalooza store! We are thrilled to have you.',
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=True
            )
        except Exception:
            pass
        return Response({'id': user.id, 
                         'email': user.email, 
                         'first_name': user.first_name, 
                         'last_name': user.last_name,
                         'token': str(refresh.access_token)
                         }, status=status.HTTP_201_CREATED)


class CheckUserView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        email = request.query_params.get('email')
        if not email:
            return Response({'detail': 'email query param required'}, status=status.HTTP_400_BAD_REQUEST)
        exists = User.objects.filter(username=email).exists()
        return Response({'exists': exists})


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        if not email or not password:
            return Response({'detail': 'Email and password required'}, status=status.HTTP_400_BAD_REQUEST)
        user = authenticate(username=email, password=password)
        if user is None:
            exists = User.objects.filter(username=email).exists()
            return Response({'detail': 'Invalid credentials', 'exists': exists}, status=status.HTTP_400_BAD_REQUEST)
        refresh = RefreshToken.for_user(user)
        return Response({'id': user.id, 
                         'email': user.email, 
                         'first_name': user.first_name, 
                         'last_name': user.last_name,
                         'token': str(refresh.access_token)})
    

class CartViewSet(viewsets.ModelViewSet):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)

    def get_object(self):
        cart, created = Cart.objects.get_or_create(user=self.request.user)
        return cart

    def list(self, request, *args, **kwargs):
        cart = self.get_object()
        serializer = self.get_serializer(cart)
        return Response(serializer.data)

    def retrieve(self, request, *args, **kwargs):
        cart = self.get_object()
        serializer = self.get_serializer(cart)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def add_item(self, request):
        """Add item to cart"""
        cart = self.get_object()
        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity', 1)

        if not product_id:
            return Response({'error': 'product_id is required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            product = DogProduct.objects.get(id=product_id)
        except DogProduct.DoesNotExist:
            return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)

        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': quantity}
        )

        if not created:
            cart_item.quantity += quantity
            cart_item.save()

        serializer = CartItemSerializer(cart_item)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['put'])
    def update_item(self, request):
        """Update item quantity in cart"""
        cart = self.get_object()
        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity')

        if not product_id or quantity is None:
            return Response({'error': 'product_id and quantity are required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            cart_item = CartItem.objects.get(cart=cart, product_id=product_id)
            if quantity <= 0:
                cart_item.delete()
                return Response({'message': 'Item removed from cart'}, status=status.HTTP_200_OK)
            else:
                cart_item.quantity = quantity
                cart_item.save()
                serializer = CartItemSerializer(cart_item)
                return Response(serializer.data, status=status.HTTP_200_OK)
        except CartItem.DoesNotExist:
            return Response({'error': 'Item not found in cart'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['delete'])
    def remove_item(self, request):
        """Remove item from cart"""
        cart = self.get_object()
        product_id = request.data.get('product_id')

        if not product_id:
            return Response({'error': 'product_id is required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            cart_item = CartItem.objects.get(cart=cart, product_id=product_id)
            cart_item.delete()
            return Response({'message': 'Item removed from cart'}, status=status.HTTP_200_OK)
        except CartItem.DoesNotExist:
            return Response({'error': 'Item not found in cart'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['delete'])
    def clear(self, request):
        """Clear all items from cart"""
        cart = self.get_object()
        cart.items.all().delete()
        return Response({'message': 'Cart cleared'}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'])
    def sync_from_local(self, request):
        """Sync cart from localStorage data"""
        cart = self.get_object()
        local_cart_items = request.data.get('items', [])

        with transaction.atomic():
            # Clear existing cart items
            cart.items.all().delete()

            # Add items from localStorage
            for item_data in local_cart_items:
                product_id = item_data.get('id')
                quantity = item_data.get('quantity', 1)

                try:
                    product = DogProduct.objects.get(id=product_id)
                    CartItem.objects.create(
                        cart=cart,
                        product=product,
                        quantity=quantity
                    )
                except DogProduct.DoesNotExist:
                    continue  # Skip invalid products

        serializer = self.get_serializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)


class UserProfileViewSet(viewsets.ModelViewSet):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserProfile.objects.filter(user=self.request.user)

    def get_object(self):
        profile, created = UserProfile.objects.get_or_create(user=self.request.user)
        return profile

    def list(self, request, *args, **kwargs):
        profile = self.get_object()
        serializer = self.get_serializer(profile)
        return Response(serializer.data)

    def retrieve(self, request, *args, **kwargs):
        profile = self.get_object()
        serializer = self.get_serializer(profile)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        profile = self.get_object()
        serializer = self.get_serializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


#about page
class AboutBannerViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AboutBanner.objects.filter(is_active=True)
    serializer_class = AboutBannerSerializer
    permission_classes = [AllowAny]

class AboutCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AboutCategory.objects.filter(is_active=True)
    serializer_class = AboutCategorySerializer
    permission_classes = [AllowAny]


#consult page
class ConsultBannerViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ConsultBanner.objects.filter(is_active=True)
    serializer_class = ConsultBannerSerializer
    permission_classes = [AllowAny]

class ConsultCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ConsultCategory.objects.filter(is_active=True)
    serializer_class = ConsultCategorySerializer
    permission_classes = [AllowAny]