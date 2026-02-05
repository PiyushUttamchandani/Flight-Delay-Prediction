# predictor/models.py
from django.db import models

class PredictionHistory(models.Model):
    MONTH = models.IntegerField()
    DAY_OF_WEEK = models.IntegerField()
    AIRLINE = models.CharField(max_length=10)
    ORIGIN_AIRPORT = models.CharField(max_length=10)
    DESTINATION_AIRPORT = models.CharField(max_length=10)
    SCHEDULED_DEPARTURE = models.IntegerField()
    DISTANCE = models.FloatField()

    predicted_label = models.IntegerField()  # 0=On-time, 1=Delayed
    prob_on_time = models.FloatField()
    prob_delayed = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        status = "DELAYED" if self.predicted_label == 1 else "ON TIME"
        return f"{self.AIRLINE} {self.ORIGIN_AIRPORT}->{self.DESTINATION_AIRPORT} ({status})"
