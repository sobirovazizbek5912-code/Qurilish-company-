
from django.shortcuts import render, get_object_or_404
from .models import Company, Building


def home(request):
    companies = Company.objects.all()
    buildings = Building.objects.all()

    return render(request, 'home.html', {
        'companies': companies,
        'buildings': buildings
    })


def company_buildings(request, company_id):
    company = get_object_or_404(Company, id=company_id)
    buildings = Building.objects.filter(company=company)

    return render(request, 'company.html', {
        'company': company,
        'buildings': buildings
    })


def building_detail(request, building_id):
    building = get_object_or_404(Building, id=building_id)

    return render(request, 'detail.html', {
        'building': building
    })
