from django.contrib import admin

from .models import *
admin.site.register(movie_tbl)
admin.site.register(reviewtbl)
admin.site.register(reviewliketbl)