# members/views.py
from django.http import HttpResponse
from django.template import loader
from .models import Member
from django.shortcuts import render

def members(request):
    mymembers = Member.objects.all().values()
    template = loader.get_template('all_members.html')
    context = {
        'mymembers': mymembers,
    }
    return HttpResponse(template.render(context, request))

def details(request, id):
    mymember = Member.objects.get(id=id)
    template = loader.get_template('details.html')
    context = {
        'mymember': mymember,
    }
    return HttpResponse(template.render(context, request))

def index(request):
    # Home page
    template = loader.get_template('index.html')
    context = {}
    return HttpResponse(template.render(context, request))

def custom_404(request, exception):
    # Custom 404 view
    template = loader.get_template('404.html')
    context = {}
    return HttpResponse(template.render(context, request), status=404)