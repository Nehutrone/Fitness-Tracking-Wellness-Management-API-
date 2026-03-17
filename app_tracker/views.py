from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from .forms import RegistrationForm, LoginForm,ProfileForm
from .models import UserProfile

def sign_up(request):
    if request.method == 'POST':
        myform = RegistrationForm(request.POST)
        if myform.is_valid():
            user = myform.save()
            login(request, user)
            return redirect('sign_in-as')
    else:
        myform = RegistrationForm()

    return render(request, 'signup.html', {'myform': myform})


def sign_in(request):
    if request.method == 'POST':
        form = LoginForm(request=request, data=request.POST)

        if form.is_valid():
            user_name = form.cleaned_data['username']
            user_password = form.cleaned_data['password']

            user = authenticate(username=user_name, password=user_password)
            if user:
                login(request, user)
                request.session['user_name'] = user_name
                return redirect('dashboard-as')

        return render(request, 'signin.html', {
            'myform': form,
            'error': 'Invalid username or password'
        })

    else:
        myform = LoginForm()
        return render(request, 'signin.html', {'myform': myform})


def sign_out(request):
    if request.method == 'POST':
        logout(request)
        return redirect('sign_up-as')
    else:
        return render(request, 'signout.html')

def dashboard(request): 
    # for ensure user
    if not request.user.is_authenticated: return redirect('sign_in-as')
    context = { 'user_name': request.user.username } 
    return render(request, 'dashboard.html', context)

@login_required(login_url='/signin/')
def profile_view(request):
    profile, created= UserProfile.objects.get_or_create(user=request.user)

    if not profile.full_name:
        return redirect('profile_edit-as')
    
    return render(request,'profile_view.html',{'profile':profile})

@login_required(login_url='/signin/')
def profile_edit(request):
    # If user has profile then get, if not then create
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    # If form is submitted
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)  # <- request.FILES
        if form.is_valid():
            form.save()  # Profile is updated
            return redirect('profile-as')
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'profile_edit.html', {'form': form})

@login_required(login_url='/signin/')
def profile_delete(request):
    profile=UserProfile.objects.get(user=request.user)

    if request.method=='POST':
        profile.delete()     #only profile deleted
        return redirect('profile_edit-as')
    return render(request,'profile_delete.html')









