from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):

    x = [
        ('Tech', 'Technologie'),
        ('House', 'Maison'),
        ('Clothes', 'Vétements'),
        ('Office', 'Bureautique')
    ]

    name = models.CharField(max_length=200, default='Name', verbose_name='Nom')
    Description = models.TextField(null=True, blank=True, verbose_name='Déscription')
    price = models.DecimalField(max_digits=5, decimal_places=2, db_index=True, verbose_name='Prix')
    image = models.ImageField(null=True, upload_to='books/%y/%m/%d', verbose_name='Photo')
    status = models.BooleanField(default=True, verbose_name='Status')
    category = models.CharField(max_length=50, default='Comedy',choices=x, db_index=True, verbose_name='Catégorie')
    rating = models.DecimalField(null=True, max_digits=3, decimal_places=2, verbose_name='Rating')
    stock = models.IntegerField(default=0, verbose_name='Stock')
    user = models.ForeignKey(User, null=True, on_delete=models.CASCADE, verbose_name='Utilisateur')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Date de création')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Date de modification')
    deleted_at = models.DateTimeField(null=True, blank=True, verbose_name='Date de suppression')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        ordering = ['name']
