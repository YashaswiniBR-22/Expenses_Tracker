from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Sum, Q
from django.utils import timezone
from datetime import datetime, timedelta
from .models import Category, Expense
from .forms import ExpenseForm, CategoryForm


def home(request):
    """Display all expenses with filtering options"""
    expenses = Expense.objects.all().order_by('-date', '-created_at')
    
    # Filter by category if provided
    category_id = request.GET.get('category')
    if category_id:
        expenses = expenses.filter(category_id=category_id)
    
    # Filter by month if provided
    month = request.GET.get('month')
    if month:
        try:
            month_date = datetime.strptime(month, '%Y-%m')
            expenses = expenses.filter(date__year=month_date.year, date__month=month_date.month)
        except ValueError:
            pass
    
    categories = Category.objects.all()
    
    # Calculate totals
    total_amount = expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    
    context = {
        'expenses': expenses,
        'categories': categories,
        'total_amount': total_amount,
        'selected_category': category_id,
        'selected_month': month,
    }
    return render(request, 'expenses/home.html', context)


def expense_detail(request, pk):
    """View a single expense detail"""
    expense = get_object_or_404(Expense, pk=pk)
    return render(request, 'expenses/expense_detail.html', {'expense': expense})


def expense_add(request):
    """Add a new expense"""
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Expense added successfully!')
            return redirect('expenses-home')
    else:
        form = ExpenseForm()
    
    return render(request, 'expenses/expense_form.html', {
        'form': form,
        'title': 'Add Expense',
        'action': 'Add'
    })


def expense_edit(request, pk):
    """Edit an existing expense"""
    expense = get_object_or_404(Expense, pk=pk)
    
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            messages.success(request, 'Expense updated successfully!')
            return redirect('expense-detail', pk=expense.pk)
    else:
        form = ExpenseForm(instance=expense)
    
    return render(request, 'expenses/expense_form.html', {
        'form': form,
        'expense': expense,
        'title': 'Edit Expense',
        'action': 'Update'
    })


def expense_delete(request, pk):
    """Delete an expense"""
    expense = get_object_or_404(Expense, pk=pk)
    
    if request.method == 'POST':
        expense.delete()
        messages.success(request, 'Expense deleted successfully!')
        return redirect('expenses-home')
    
    return render(request, 'expenses/expense_confirm_delete.html', {'expense': expense})


def summary(request):
    """Display summary statistics"""
    # Get current month and year
    now = timezone.now()
    current_month = now.month
    current_year = now.year
    
    # Get selected month/year from request or use current
    selected_month = request.GET.get('month', f'{current_year}-{current_month:02d}')
    try:
        month_date = datetime.strptime(selected_month, '%Y-%m')
        year = month_date.year
        month = month_date.month
    except ValueError:
        year = current_year
        month = current_month
    
    # Calculate monthly total
    monthly_expenses = Expense.objects.filter(date__year=year, date__month=month)
    monthly_total = monthly_expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    
    # Calculate total by category for the month
    category_totals = monthly_expenses.values('category__name').annotate(
        total=Sum('amount')
    ).order_by('-total')
    
    # Calculate overall total (all time)
    overall_total = Expense.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    
    # Get expense count
    expense_count = monthly_expenses.count()
    overall_count = Expense.objects.count()
    
    # Get top expenses for the month
    top_expenses = monthly_expenses.order_by('-amount')[:5]
    
    # Format month name
    month_names = ['January', 'February', 'March', 'April', 'May', 'June',
                   'July', 'August', 'September', 'October', 'November', 'December']
    month_name = month_names[month - 1] if 1 <= month <= 12 else ''
    
    context = {
        'monthly_total': monthly_total,
        'overall_total': overall_total,
        'category_totals': category_totals,
        'expense_count': expense_count,
        'overall_count': overall_count,
        'top_expenses': top_expenses,
        'selected_month': selected_month,
        'year': year,
        'month': month,
        'month_name': month_name,
    }
    
    return render(request, 'expenses/summary.html', context)

