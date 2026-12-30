from django.shortcuts import render ,redirect
from django.contrib.auth.decorators import login_required
from .forms import HotelRegistrationForm
# Create your views here.

@login_required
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

