from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
#
# function based view
# def home(request):
#     return HttpResponse("welcome home")
#
#
# def index(request):
#     return HttpResponse("index page")
#
# def new(request):
#     return HttpResponse("new page")


#
def home(request):
    context={'name':'ajith','age':20}
    return render(request,'home.html',context)
#
#
def index(request):
    return render(request,'index.html')
#



