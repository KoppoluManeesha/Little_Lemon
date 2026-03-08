# from django.http import HttpResponse
from django.shortcuts import render
from .forms import BookingForm
from .models import Menu



# Create your views here.
def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def book(request):
    form = BookingForm()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
    context = {'form':form}
    return render(request, 'book.html', context)

# Add your code here to create new views

def menu(request):
    menu_data = Menu.objects.all() #It store the all menu data in this variable
    return render(request, 'menu.html',{'menu': menu_data})
 #inside html file want to use menu data use menu variable
def display_menu_item(request, pk):#pk-primary key
    if pk:
        menu_item=Menu.objects.get(pk=pk)
    else:
        menu_item=''
    return render( request, 'menu_item.html', {'menu_item': menu_item})

