"""
URL configuration for fishing_club project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from api.views import (
    ListFishermanView,
    CreateFishermanView,
    FishermanDetail,
    ListFishingSpotView,
    FishingSpotDetail,
    ListEquipmentView,
    EquipmentDetail,
    ListBookingView,
    CreateBookingView,
    BookingDetail,
    ListCatchView,
    CreateCatchView,
    CatchDetail,
    )

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/fishermen/', ListFishermanView.as_view()),
    path('api/fishermen/create', CreateFishermanView.as_view()),
    path('api/fishermen/<pk>', FishermanDetail.as_view()),
    path('api/fishing-spots/<pk>', FishingSpotDetail.as_view()),
    path('api/fishing-spots/', ListFishingSpotView.as_view()),
    path('api/equipment/', ListEquipmentView.as_view()),
    path('api/equipment/<pk>', EquipmentDetail.as_view()),
    path('api/bookings/', ListBookingView.as_view()),
    path('api/bookings/create', CreateBookingView.as_view()),
    path('api/bookings/<pk>', BookingDetail.as_view()),
    path('api/catches/', ListCatchView.as_view()),
    path('api/catches/create', CreateCatchView.as_view()),
    path('api/catches/<pk>', CatchDetail.as_view()),
]
