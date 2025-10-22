from rest_framework import serializers
from .models import Fisherman, FishingSpot, Equipment, Booking, Catch

class FishermanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fisherman
        fields = ['name', 'email', 'phone']

class FishingSpotSerializer(serializers.ModelSerializer):
    class Meta:
        model = FishingSpot
        fields = ['name', 'description', 'price_per_day']

class EquipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipment
        fields = ['name', 'type', 'daily_rental_price']

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['fisherman', 'fishing_spot', 'start_date', 'end_date']

class CatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Catch
        fields = ['booking', 'fish_type', 'weight']