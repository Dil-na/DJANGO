from django.shortcuts import render
from django.contrib.auth.models import User

# Create your views here.
def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']
        email = request.POST['email']
        if password == confirm_password:
            user = User.objects.create_user(username=username, password=password, email=email)
            user.save()
        else:
            return render(request, 'account/signup.html', {'error': 'Passwords do not match.'})
    return render(request, 'account/signup.html')