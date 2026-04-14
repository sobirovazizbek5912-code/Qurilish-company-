from django.urls import path
from .views import home, company_buildings, building_detail

urlpatterns = [
    path('', home, name='home'),
    path('company/<int:company_id>/', company_buildings, name='company'),
    path('building/<int:building_id>/', building_detail, name='detail'),
]