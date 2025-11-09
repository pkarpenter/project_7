from django.shortcuts import render
from django.http import HttpResponse

def index(request):
 return render(request, "shop/index.html")
 # return HttpResponse("<h1>Hello Pramod i m shop</h1>")




