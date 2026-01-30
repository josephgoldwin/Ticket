from django.db import models

class Bus(models.Model):
    uname = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    start_from = models.CharField(max_length=100)
    stop_to = models.CharField(max_length=100)
    amount = models.FloatField()
    ticket_date = models.DateTimeField(auto_now_add=True)
    

    class Meta:
        db_table = "bus"

    def __str__(self):
        return self.uname
