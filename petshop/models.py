from django.db import models
from django.contrib.auth.models import User

# Create your models here.

#Navbar 
class Logo(models.Model):
    logo=models.ImageField(upload_to='images/')


#productpage
class DogProduct(models.Model):
    image1=models.ImageField(upload_to='images/')
    image2=models.ImageField(upload_to='images/')
    image3=models.ImageField(upload_to='images/')
    image4=models.ImageField(upload_to='images/')
    image5=models.ImageField(upload_to='images/')
    productname=models.CharField(max_length=300)
    brand=models.CharField(max_length=200)
    productdetail=models.TextField()
    listdeatil=models.JSONField(default=list, blank=True, null=True,)
    importername=models.CharField(max_length=300, blank=True, null=True,)
    address=models.CharField(max_length=300, blank=True, null=True,)
    manufactured=models.CharField(max_length=300, blank=True, null=True,)
    price=models.DecimalField(max_digits=10, decimal_places=2)
    ratings=models.IntegerField()
    sizeinKG=models.JSONField(default=list)
    descriptiontitle1=models.TextField(blank=True, null=True)
    descriptiondetail1=models.TextField(blank=True, null=True)
    descriptiontitle2=models.TextField(blank=True, null=True)
    descriptiondetail2=models.TextField(blank=True, null=True)
    descriptiontitle3=models.TextField(blank=True, null=True)
    descriptiondetail3=models.TextField(blank=True, null=True)
    descriptiontitle4=models.TextField(blank=True, null=True)
    descriptiondetail4=models.TextField(blank=True, null=True)
    descriptiontitle5=models.TextField(blank=True, null=True)
    descriptiondetail5=models.TextField(blank=True, null=True)


    def __str__(self):
        return self.productname

class CatProduct(models.Model):
    image1=models.ImageField(upload_to='images/')
    image2=models.ImageField(upload_to='images/')
    image3=models.ImageField(upload_to='images/')
    image4=models.ImageField(upload_to='images/')
    image5=models.ImageField(upload_to='images/')
    productname=models.CharField(max_length=300)
    brand=models.CharField(max_length=200)
    productdetail=models.TextField()
    listdeatil=models.JSONField(default=list, blank=True, null=True,)
    importername=models.CharField(max_length=300, blank=True, null=True,)
    address=models.CharField(max_length=300, blank=True, null=True,)
    manufactured=models.CharField(max_length=300, blank=True, null=True,)
    price=models.DecimalField(max_digits=10, decimal_places=2)
    ratings=models.IntegerField()
    sizeinKG=models.JSONField(default=list)
    descriptiontitle1=models.TextField(blank=True, null=True)
    descriptiondetail1=models.TextField(blank=True, null=True)
    descriptiontitle2=models.TextField(blank=True, null=True)
    descriptiondetail2=models.TextField(blank=True, null=True)
    descriptiontitle3=models.TextField(blank=True, null=True)
    descriptiondetail3=models.TextField(blank=True, null=True)
    descriptiontitle4=models.TextField(blank=True, null=True)
    descriptiondetail4=models.TextField(blank=True, null=True)
    descriptiontitle5=models.TextField(blank=True, null=True)
    descriptiondetail5=models.TextField(blank=True, null=True)


    def __str__(self):
        return self.productname
    
class SmallpetProduct(models.Model):
    image1=models.ImageField(upload_to='images/')
    image2=models.ImageField(upload_to='images/')
    image3=models.ImageField(upload_to='images/')
    image4=models.ImageField(upload_to='images/')
    image5=models.ImageField(upload_to='images/')
    productname=models.CharField(max_length=300)
    brand=models.CharField(max_length=200)
    productdetail=models.TextField()
    listdeatil=models.JSONField(default=list, blank=True, null=True,)
    importername=models.CharField(max_length=300, blank=True, null=True,)
    address=models.CharField(max_length=300, blank=True, null=True,)
    manufactured=models.CharField(max_length=300, blank=True, null=True,)
    price=models.DecimalField(max_digits=10, decimal_places=2)
    ratings=models.IntegerField()
    sizeinKG=models.JSONField(default=list)
    descriptiontitle1=models.TextField(blank=True, null=True)
    descriptiondetail1=models.TextField(blank=True, null=True)
    descriptiontitle2=models.TextField(blank=True, null=True)
    descriptiondetail2=models.TextField(blank=True, null=True)
    descriptiontitle3=models.TextField(blank=True, null=True)
    descriptiondetail3=models.TextField(blank=True, null=True)
    descriptiontitle4=models.TextField(blank=True, null=True)
    descriptiondetail4=models.TextField(blank=True, null=True)
    descriptiontitle5=models.TextField(blank=True, null=True)
    descriptiondetail5=models.TextField(blank=True, null=True)


    def __str__(self):
        return self.productname


# Home content managed from admin
class HomeBanner(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='images/')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class HomeCategory(models.Model):
    title = models.CharField(max_length=120)
    image = models.ImageField(upload_to='images/')
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.title


class HomeSection(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True, null=True)
    banner_image = models.ImageField(upload_to='images/')
    products = models.ManyToManyField(DogProduct, blank=True, related_name='home_sections')
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.title


class HomeService(models.Model):
    title = models.CharField(max_length=120)
    description = models.CharField(max_length=300)
    image = models.ImageField(upload_to='images/')
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.title


# About content managed from admin
class AboutBanner(models.Model):
    image = models.ImageField(upload_to='images/')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

class AboutCategory(models.Model):
    title = models.CharField(max_length=120)
    image = models.ImageField(upload_to='images/')
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.title


#Consult a vet content managed from admin
class ConsultBanner(models.Model):
    image = models.ImageField(upload_to='images/')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

class ConsultCategory(models.Model):
    title = models.CharField(max_length=120)
    image = models.ImageField(upload_to='images/')
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.title
    

class VetDoctor(models.Model):
    name = models.CharField(max_length=150)
    speciality = models.CharField(max_length=200)
    experience_years = models.PositiveIntegerField(default=0)
    qualification = models.CharField(max_length=200, blank=True, null=True)
    image = models.ImageField(upload_to='images/')
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.name

# Checkout/Order
class Order(models.Model):
    # buyer info
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150, blank=True, null=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30)

    # address
    country = models.CharField(max_length=120)
    address = models.CharField(max_length=300)
    address2 = models.CharField(max_length=300, blank=True, null=True)
    city = models.CharField(max_length=120)
    state = models.CharField(max_length=120)
    pincode = models.CharField(max_length=20)

    # order data
    items = models.JSONField(default=list)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    shipping = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.first_name}"
    

# User Profile Model
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=30, blank=True, null=True)
    country = models.CharField(max_length=120, blank=True, null=True)
    address = models.CharField(max_length=300, blank=True, null=True)
    address2 = models.CharField(max_length=300, blank=True, null=True)
    city = models.CharField(max_length=120, blank=True, null=True)
    state = models.CharField(max_length=120, blank=True, null=True)
    pincode = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def _str_(self):
        return f"Profile for {self.user.email}"

# Cart Models
class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def _str_(self):
        return f"Cart for {self.user.email}"

    @property
    def total_items(self):
        return sum(item.quantity for item in self.items.all())

    @property
    def total_price(self):
        return sum(item.total_price for item in self.items.all())


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(DogProduct, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['cart', 'product']

    def _str_(self):
        return f"{self.quantity}x {self.product.productname} in {self.cart.user.email}'s cart"

    @property
    def total_price(self):
        return self.product.price * self.quantity