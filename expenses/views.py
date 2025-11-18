

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Expense

def home(request):
	return render(request, 'expenses/home.html')

def signup(request):
	if request.method == 'POST':
		form = UserCreationForm(request.POST)
		if form.is_valid():
			user = form.save()
			login(request, user)
			return redirect('expense_list')
	else:
		form = UserCreationForm()
	return render(request, 'expenses/signup.html', {'form': form})

@login_required
def expense_list(request):
	expenses = Expense.objects.filter(user=request.user).order_by('-date', '-created_at')
	return render(request, 'expenses/expense_list.html', {'expenses': expenses})

@login_required
def add_expense(request):
	if request.method == 'POST':
		title = request.POST.get('title')
		amount = request.POST.get('amount')
		category = request.POST.get('category')
		date = request.POST.get('date')
		description = request.POST.get('description')
		Expense.objects.create(user=request.user, title=title, amount=amount, category=category, date=date, description=description)
		return redirect('expense_list')
	return render(request, 'expenses/add_expense.html')

@login_required
def edit_expense(request, pk):
	expense = get_object_or_404(Expense, pk=pk, user=request.user)
	if request.method == 'POST':
		expense.title = request.POST.get('title')
		expense.amount = request.POST.get('amount')
		expense.category = request.POST.get('category')
		expense.date = request.POST.get('date')
		expense.description = request.POST.get('description')
		expense.save()
		return redirect('expense_list')
	return render(request, 'expenses/edit_expense.html', {'expense': expense})

@login_required
def delete_expense(request, pk):
	expense = get_object_or_404(Expense, pk=pk, user=request.user)
	if request.method == 'POST':
		expense.delete()
		return redirect('expense_list')
	return render(request, 'expenses/confirm_delete.html', {'expense': expense})
