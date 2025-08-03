from django.shortcuts import render, get_object_or_404, redirect
from .models import Event, Booking
from .forms import EventForm, BookingForm
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now
from django.contrib import messages

def home(request):
    # Show upcoming events
    events = Event.objects.filter(date__gte=now()).order_by('date')
    return render(request, "home.html", {"events": events})

@login_required
def create_event(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.available_tickets = event.total_tickets
            event.save()
            messages.success(request, "Event Created Successfully ✅")
            return redirect('home')
        else:
            messages.error(request, "Something went wrong. Please try again.")
    else:
        form = EventForm()
    return render(request, "create_event.html", {"form": form})

def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, "Please login to book tickets.")
            return redirect('login')

        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.event = event

            if booking.tickets <= event.available_tickets:
                event.available_tickets -= booking.tickets
                event.save()
                booking.save()
                messages.success(request, "Tickets booked successfully 🎟️")
                return redirect('home')
            else:
                messages.error(request, "Not enough tickets available.")
    else:
        form = BookingForm()

    return render(request, 'detail.html', {'event': event, 'form': form})
