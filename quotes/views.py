from django.shortcuts import render
from django.conf import settings
from django.contrib.staticfiles import finders
from django.urls import reverse
import os,random

# Create your views here.
def home(request):
  
    image_dir=finders.find('quotes/images')
    image_list=os.listdir(image_dir)
    random_image=random.choice(image_list)
    print(random_image)
    context={'image_path':f'quotes/images/{random_image}'}
    return render(request,'quotes/home.html',context)

def about_page(request):
   
    return render(request,'quotes/about.html')

def contact(request):
    
    return render(request,'quotes/contact.html')