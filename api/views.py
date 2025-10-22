from django.shortcuts import render
from rest_framework import generics
from .models import Fisherman, FishingSpot, Equipment, Booking, Catch
from .serializers import FishermanSerializer, FishingSpotSerializer, EquipmentSerializer, BookingSerializer, CatchSerializer

class ListFishermanView(generics.ListAPIView):
    queryset = Fisherman.objects.all()
    serializer_class = FishermanSerializer

class CreateFishermanView(generics.CreateAPIView):
    queryset = Fisherman.objects.all()
    serializer_class = FishermanSerializer

class FishermanDetail(generics.RetrieveAPIView):
    queryset = Fisherman.objects.all()
    serializer_class = FishermanSerializer

class ListFishingSpotView(generics.ListAPIView):
    queryset = FishingSpot.objects.all()
    serializer_class = FishingSpotSerializer

class FishingSpotDetail(generics.RetrieveAPIView):
    queryset = FishingSpot.objects.all()
    serializer_class = FishingSpotSerializer

class ListEquipmentView(generics.ListAPIView):
    queryset = Equipment.objects.all()
    serializer_class = EquipmentSerializer

class EquipmentDetail(generics.RetrieveAPIView):
    queryset = Equipment.objects.all()
    serializer_class = EquipmentSerializer

class ListBookingView(generics.ListAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

class CreateBookingView(generics.CreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

class BookingDetail(generics.RetrieveAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

class ListCatchView(generics.ListAPIView):
    queryset = Catch.objects.all()
    serializer_class = CatchSerializer

class CreateCatchView(generics.CreateAPIView):
    queryset = Catch.objects.all()
    serializer_class = CatchSerializer

class CatchDetail(generics.RetrieveAPIView):
    queryset = Catch.objects.all()
    serializer_class = CatchSerializer