from django.shortcuts import render ,redirect , get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import HotelRegistrationForm
from .models import Hotel
from datetime import datetime
# Create your views here.


# Create Operation--------------------------------------
@login_required(login_url='/admin')
def register_hotel(request):
    if request.method == 'POST':
        form = HotelRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            hotel = form.save(commit=False)
            hotel.hotel_owner=request.user
            hotel.save()
            return redirect('register_hotel')
        
    else: 
        form = HotelRegistrationForm()
        return render(request, 'hotels/register_hotel.html',{'form':form})


# Read Operation-------------------------------------------
@login_required(login_url='/admin')
def hotel_dashboard(requset):
    hotels = Hotel.objects.filter(
        hotel_owner=requset.user    
    )
    print(hotels)   
    return render(requset , 'hotels/dashboard.html', {'hotels':hotels})


def testing_dashboard(request):
    hotels = Hotel.objects.filter(hotel_owner= request.user)
    d_t = datetime.now()
    context = {
        'hotel': hotels,
        'total_hotel':hotels.count(),
        'time': d_t,

    }
    return render(request, 'dashboard.html', context)


# Update Operation----------------------------------------
@login_required
def edit_hotel(request, hotel_id):
    hotel = get_object_or_404(
        Hotel,
        id=hotel_id,
        hotel_owner= request.user
        )
    if request.method == "POST":
        form = HotelRegistrationForm(
            request.POST,
            request.FILES,
            instance=hotel
        )
        if form.is_valid():
            form.save()
            return redirect('hotel_dashboard')
    else:
        form = HotelRegistrationForm(instance=hotel)

    return render(request, 'hotels/edit_hotel.html',{'form':form})


# Delete Operation---------------------------------------
def delete_hotel(request, hotel_id):
    hotel = get_object_or_404(Hotel, id=hotel_id, hotel_owner=request.user)
    if request.method == "POST":
        hotel.delete()
        return redirect('hotel_dashboard')
    
    return render(request, 'hotels/delete_hotel.html', {'hotel':hotel})
    

