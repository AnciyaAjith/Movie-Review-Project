from django.db import models
from customerapp.models import *

class movie_tbl(models.Model):
    CATEGORY_CHOICES=[
        ('action','action'),
        ('drama','drama'),
        ('comedy','comedy'),
        ('others','others'),
    ]
    movie_name=models.CharField(max_length=100)
    movie_description=models.TextField(blank=True,null=True)
    movie_genre=models.CharField(choices=CATEGORY_CHOICES,default='others',max_length=20)
    movie_poster=models.FileField(upload_to='pictures')
    movie_releasedate=models.DateField()

class reviewtbl(models.Model):
    RATING_CHOICE=(
        (1,'1 star'),
        (2,'2 star'),
        (3,'3 star'),
        (4,'4 star'),
        (5,'5 star')

    )
    user=models.ForeignKey(customertbl,on_delete=models.CASCADE)
    movie=models.ForeignKey(movie_tbl,on_delete=models.CASCADE)
    rating=models.IntegerField(choices=RATING_CHOICE)
    review_title=models.CharField(max_length=200)
    comment=models.TextField()
    review_date=models.DateField(auto_now_add=True)
class reviewliketbl(models.Model):
    user=models.ForeignKey(customertbl,on_delete=models.CASCADE)
    review=models.ForeignKey(reviewtbl,on_delete=models.CASCADE)
    is_like=models.BooleanField()