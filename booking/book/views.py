from django.shortcuts import get_object_or_404, redirect, render
from .forms import CounselorForm 


from .models import Counselor
def home(request):
    return render(request,'home.html')


def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')
def add_counselor(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        specialisation = request.POST.get('specialisation')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        date = request.POST.get('date')
        time = request.POST.get('time')
        Counselor.objects.create(name=name, specialisation=specialisation, email=email, phone_number=phone_number, date=date, time=time )

       
        return redirect('views')
    return render(request, 'add_counselor.html')
def views_list(request):
    counselors = Counselor.objects.all()
    return render(request, 'views.html', {'counselors': counselors})
def edit_counselor(request, counselor_id):
    counselor = Counselor.objects.get(id=counselor_id)
    if request.method == 'POST':
        counselor= get_object_or_404(Counselor, id=counselor_id)
        if form.is_valid():
            form.save()
            return redirect('views')
        else:
            form = CounselorForm(instance=counselor)
    return render(request, 'edit_counselor.html', {'form': form, 'counselor': counselor})
def delete_counselor(request, counselor_id):
    counselor = Counselor.objects.get(id=counselor_id)
    counselor.delete()
    return redirect('views')
   
def add_counselor(request):
    if request.method == 'POST':
        form = CounselorForm(request.POST)
        print("POST DATA:", request.POST)
        print("FORM ERRORS:", form.errors)
        if form.is_valid():
            form.save()
            return redirect('views')
        else:
            print("Form is not valid")
    else:
        form = CounselorForm()
    return render(request, 'add_counselor.html', {'form': form})
def feedback(request):
    return render(request,'feedback.html')
def sessions(request):
    return render(request,'sessions.html')
def dashboard(request):
    return render(request,'dashboard.html')
