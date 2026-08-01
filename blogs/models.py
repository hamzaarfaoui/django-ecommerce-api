from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):

    x = [
        ('Comedy', 'Comédie'),
        ('Romance', 'Romance'),
        ('Horror', 'Horreur'),
        ('Kids', 'Enfants')
    ]

    title = models.CharField(max_length=200, default='Name', verbose_name='Titre')
    content = models.TextField(null=True, blank=True, verbose_name='Déscription')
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
        return self.title
    
    class Meta:
        verbose_name = 'Book'
        verbose_name_plural = 'Books'
        ordering = ['title']

class Review(models.Model):
    book = models.ForeignKey(Book, null=True, on_delete=models.CASCADE,related_name='reviews')
    user = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    rating = models.IntegerField(default=0)
    comment = models.TextField(max_length=1000,default="",blank=False) 
    create_at = models.DateTimeField(auto_now_add=True) 
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Date de modification')
    deleted_at = models.DateTimeField(null=True, blank=True, verbose_name='Date de suppression')

    def __str__(self):
        return self.comment
