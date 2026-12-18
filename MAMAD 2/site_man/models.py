from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class stock(models.Model):
    name = models.CharField(max_length=200 , verbose_name='name')
    price = models.BigIntegerField(verbose_name='price')
    stock = models.IntegerField()
    date = models.DateTimeField(auto_now=True)
    image = models.ImageField(
        upload_to='models.products/',
        default='products/OIP.jpg'
    )
    

    choice_status = [
        ('1' , 'active'),
        ('2' , 'deactive'),
    ]

    status = models.CharField( choices=choice_status ,verbose_name='status' ,  default=1)

    Discount = models.BooleanField(default=True)

    discription = models.CharField(max_length=250 , verbose_name='discription')

    def __str__(self):
        return self.name


class Review(models.Model):
    product = models.ForeignKey(stock, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('product', 'user')

    def __str__(self):
        return f'{self.user} - {self.product}'
        