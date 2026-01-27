from django.contrib import admin

# Register your models here.

from . import models

admin.site.register(models.Movie)

admin.site.register(models.Certification)

admin.site.register(models.Language)

admin.site.register(models.Cast)

admin.site.register(models.Genre)