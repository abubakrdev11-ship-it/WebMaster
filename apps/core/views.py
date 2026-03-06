from django.shortcuts import render
from django.views import View
from .models import SiteInfo

# Create your views here.

def index(request):
    try:
        site_info = SiteInfo.objects.first()
    except SiteInfo.DoesNotExist:
        site_info = None
    
    return render(request, 'index.html', {'site_info': site_info})