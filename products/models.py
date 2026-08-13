from django.db import models

class Flavor(models.Model):
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('cupcakes', 'Cupcakes'),
        ('foil_cakes', 'Foil Cakes'),
        ('large_cakes', 'Large Cakes'),
        ('parfaits', 'Cake Parfaits'),
        ('new_category', 'New Category'), 
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField()
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    available_flavors = models.ManyToManyField(Flavor)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(
        default=False,
        help_text='Featured products are highlighted on the homepage.'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.get_category_display()}"

    class Meta:
        ordering = ['category', 'name']


