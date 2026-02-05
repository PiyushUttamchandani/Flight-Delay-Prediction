# predictor/admin.py
from django.contrib import admin
from .models import PredictionHistory

admin.site.register(PredictionHistory)