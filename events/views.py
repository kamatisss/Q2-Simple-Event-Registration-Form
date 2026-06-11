from django.shortcuts import render
from .forms import EventRegistrationForm

def register_event(request):
    success_message = False

    if request.method == 'POST':
        form = EventRegistrationForm(request.POST)
        if form.is_valid():
            form.save() # Saves valid data to the database
            success_message = True
            form = EventRegistrationForm() # Clear the form after successful submission
    else:
        form = EventRegistrationForm()

    return render(request, 'register.html', {
        'form': form, 
        'success_message': success_message
    })
