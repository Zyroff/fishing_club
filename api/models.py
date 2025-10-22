from django.db import models

class Fisherman(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

class FishingSpot(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price_per_day = models.DecimalField(max_digits=8, decimal_places=2)
                                        
class Equipment(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50)
    daily_rental_price = models.DecimalField(max_digits=8, decimal_places=2)

class Booking(models.Model):
    fisherman = models.ForeignKey(Fisherman, on_delete=models.CASCADE)
    fishing_spot = models.ForeignKey(FishingSpot, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()

class Catch(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    fish_type = models.CharField(max_length=50)
    weight = models.DecimalField(max_digits=6, decimal_places=2)