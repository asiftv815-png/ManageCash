from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from ManageCash.forms import *
from ManageCash.models import *
from django.contrib.auth.decorators import login_required
from django.db.models import Sum

# Create your views here.

def register_page(request):
    if request.method == 'POST':
        form_data = RegistrationForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('login_page')
    form_data = RegistrationForm()
    context = {
        'form_data' : form_data,
        'form_title' : 'Register Form',
        'form_btn' : 'Register',
    }
    return render(request, 'master/base_form.html', context)
def login_page(request):
    if request.method == 'POST':
        form_data = LoginForm(request, request.POST)
        if form_data.is_valid():
            user = form_data.get_user()
            if user:
                login(request, user)
                return redirect('dashboard_page')
            
    form_data = LoginForm()
    context = {
        'form_data' : form_data,
        'form_title' : 'Login Form',
        'form_btn' : 'Login',
    }
    return render(request, 'master/base_form.html', context)


@login_required
def dashboard_page(request):
    cash_data = AddCash.objects.filter(user = request.user)
    expence_data = Expence.objects.filter(user = request.user)

    total_income = cash_data.aggregate(
        total = Sum('amount')
    )['total'] or 0
    total_expence = expence_data.aggregate(
        total = Sum('amount')
    )['total'] or 0

    current_balance = total_income - total_expence

    context= {
        'total_income' : total_income , 
        'total_expence' : total_expence,
        'current_balance' : current_balance,
        'cash_data' : cash_data,
        'expence_data' : expence_data,
    }
                                

    return render(request, 'dashboard_page.html', context)

@login_required
def logout_page(request):
    logout(request)
    return redirect('login_page')


@login_required
def updateProfilepage(request):
    current_user = request.user
    if request.method == 'POST':
        form_data = UpdateProfile(request.POST, instance=current_user)
        if form_data.is_valid():
            form_data.save()
            return redirect('dashboard_page')
    form_data = UpdateProfile(instance=current_user)
    context = {
        'form_data' : form_data,
        'form_title' : 'Update Profile Form',
        'form_btn' : 'Update',
    }
    return render(request, 'master/base_form.html', context)

@login_required
def cash_list(request):
    cash_data = AddCash.objects.filter(user=request.user)

    context = {
        'cash_data' : cash_data ,
    }

    return render(request, 'cash_list.html', context)

@login_required
def add_cash(request):
    if request.method == 'POST':
        cash_data = AddCashForm(request.POST)
        if cash_data.is_valid():
            data = cash_data.save(commit=False)
            data.user = request.user
            data.save()
            return redirect('cash_list')
    cash_data = AddCashForm()
    context = {
        'form_data' : cash_data,
        'form_title' : 'Add Cash Form',
        'form_btn' : 'Add',
    }
    return render(request, 'master/base_form.html', context)

@login_required
def update_cash(request, id):
    prev_data = AddCash.objects.get(id = id)
    if request.method == 'POST':
        cash_data = AddCashForm(request.POST, instance=prev_data)
        if cash_data.is_valid():
            data = cash_data.save(commit=False)
            data.user = request.user
            data.save()
            return redirect('cash_list')
        
    cash_data = AddCashForm(instance=prev_data)
    context = {
        'form_data' : cash_data,
        'form_title' : 'Update Cash Form',
        'form_btn' : 'Update',
    }
    return render(request, 'master/base_form.html', context)

@login_required
def delete_cash(request, id):
    cash_data = AddCash.objects.get(id = id)
    cash_data.delete()
    return redirect('cash_list')

@login_required
def expence_list(request):
    expence_data = Expence.objects.filter(user=request.user)

    context = {
        'expence_data' : expence_data ,
    }

    return render(request, 'expence_list.html', context)


@login_required
def expence(request):
    if request.method == 'POST':
        expence_data = ExpenceForm(request.POST)
        if expence_data.is_valid():
            data = expence_data.save(commit=False)
            data.user = request.user
            data.save()
            return redirect('expence_list')
    expence_data = ExpenceForm()
    context = {
        'form_data' : expence_data,
        'form_title' : 'Expence Form',
        'form_btn' : 'Expence',
    }
    return render(request, 'master/base_form.html', context)

@login_required
def update_expence(request, id):
    prev_data = Expence.objects.get(id = id)
    if request.method == 'POST':
        expence_data = ExpenceForm(request.POST, instance=prev_data)
        if expence_data.is_valid():
            data = expence_data.save(commit=False)
            data.user = request.user
            data.save()
            return redirect('expence_list')
        
    expence_data = ExpenceForm(instance=prev_data)
    context = {
        'form_data' : expence_data,
        'form_title' : 'Update Expence Form',
        'form_btn' : 'Update',
    }
    return render(request, 'master/base_form.html', context)

@login_required
def delete_expence(request, id):
    expence_data = Expence.objects.get(id = id)
    expence_data.delete()
    return redirect('expence_list')