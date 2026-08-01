from django.db import models
import uuid
from operator import mod 
from django.contrib.auth.models import User
from blogs.models import Book

# Create your models here.

class OrderStatus(models.TextChoices):
    PROCESSING = 'Processing'
    SHIPPED = 'Shipped'
    DELIVERED = 'Delivered'

class PaymentStatus(models.TextChoices):
    PAID = 'Paid'
    UNPAID = 'Unpaid' 

class PaymentMode(models.TextChoices):
    COD = 'COD'
    CARD = 'CARD' 

class Order(models.Model):
    code = models.CharField(max_length=20, default="", blank=False)
    city = models.CharField(max_length=400, default="", blank=False)
    zip_code = models.CharField(max_length=100, default="", blank=False)
    street = models.CharField(max_length=500, default="", blank=False)
    state = models.CharField(max_length=100, default="", blank=False)
    country = models.CharField(max_length=100, default="", blank=False)
    phone_no = models.CharField(max_length=100, default="", blank=False)
    total_amount = models.IntegerField( default=0 )
    payment_status = models.CharField(max_length=30, choices=PaymentStatus.choices, default=PaymentStatus.UNPAID)
    payment_mode = models.CharField(max_length=30, choices=PaymentMode.choices, default=PaymentMode.COD)
    status = models.CharField(max_length=60, choices=OrderStatus.choices, default=OrderStatus.PROCESSING)
    user = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    createAt = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Générer le code uniquement s'il n'existe pas encore (à la création)
        if not self.code:
            # Génère un code du type "ORD-8F2B9A1C" (10 caractères hexadécimaux majuscules)
            random_str = str(uuid.uuid4()).upper()[:10]
            self.code = f"ORD-{random_str}"
            
            # Sécurité supplémentaire si par miracle le code existe déjà
            while Order.objects.filter(code=self.code).exists():
                random_str = str(uuid.uuid4()).upper()[:8]
                self.code = f"ORD-{random_str}"
                
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Order {self.code} - {self.user.first_name} {self.user.last_name}"

class OrderItem(models.Model):
    book = models.ForeignKey(Book, null=True, on_delete=models.SET_NULL)
    order = models.ForeignKey(Order, null=True, on_delete=models.CASCADE,related_name='orderitems')
    name = models.CharField(max_length=200, default="", blank=False)
    quantity = models.IntegerField( default=1 )
    price = models.DecimalField( max_digits=7, decimal_places=2,blank=False )

    def __str__(self):
        return self.name
