from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import Order, OrderUpdate
from .forms import OrderForm, OrderUpdateForm, OrderStatusForm
from services.models import Service

@login_required
def create_order(request, slug):
    """
    Create an order for a service
    """
    service = get_object_or_404(Service, slug=slug)
    
    if request.user == service.freelancer:
        messages.error(request, 'You cannot order your own service.')
        return redirect('services:service_detail', slug=slug)
    
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.service = service
            order.client = request.user
            order.freelancer = service.freelancer
            order.price = service.price
            order.due_date = timezone.now() + timedelta(days=service.delivery_time)
            order.save()
            
            # Update service order count
            service.total_orders += 1
            service.save()
            
            messages.success(request, 'Order created successfully!')
            return redirect('orders:order_detail', order_id=order.id)
    else:
        form = OrderForm()
    
    return render(request, 'orders/create_order.html', {'form': form, 'service': service})


@login_required
def order_detail(request, order_id):
    """
    Order detail page
    """
    order = get_object_or_404(Order, id=order_id)
    
    if request.user not in [order.client, order.freelancer]:
        messages.error(request, 'You do not have permission to view this order.')
        return redirect('home')
    
    updates = order.updates.all()
    
    context = {
        'order': order,
        'updates': updates,
        'is_client': request.user == order.client,
        'is_freelancer': request.user == order.freelancer,
    }
    return render(request, 'orders/order_detail.html', context)


@login_required
def add_order_update(request, order_id):
    """
    Add an update to an order
    """
    order = get_object_or_404(Order, id=order_id)
    
    if request.user not in [order.client, order.freelancer]:
        messages.error(request, 'You do not have permission to update this order.')
        return redirect('home')
    
    if request.method == 'POST':
        form = OrderUpdateForm(request.POST, request.FILES)
        if form.is_valid():
            update = form.save(commit=False)
            update.order = order
            update.updated_by = request.user
            update.save()
            messages.success(request, 'Update added successfully!')
            return redirect('orders:order_detail', order_id=order.id)
    else:
        form = OrderUpdateForm()
    
    return render(request, 'orders/add_update.html', {'form': form, 'order': order})


@login_required
def update_order_status(request, order_id):
    """
    Update order status
    """
    order = get_object_or_404(Order, id=order_id)
    
    # Only freelancer can accept/complete, client can cancel
    if request.user == order.freelancer:
        allowed_statuses = ['accepted', 'in_progress', 'completed']
    elif request.user == order.client:
        allowed_statuses = ['cancelled']
    else:
        messages.error(request, 'You do not have permission to update this order.')
        return redirect('home')
    
    if request.method == 'POST':
        form = OrderStatusForm(request.POST, instance=order)
        if form.is_valid():
            new_status = form.cleaned_data['status']
            if new_status in allowed_statuses:
                if new_status == 'accepted':
                    order.accepted_at = timezone.now()
                elif new_status == 'completed':
                    order.completed_at = timezone.now()
                order.status = new_status
                order.save()
                messages.success(request, f'Order status updated to {new_status}.')
            else:
                messages.error(request, 'You do not have permission to set this status.')
            return redirect('orders:order_detail', order_id=order.id)
    else:
        form = OrderStatusForm(instance=order)
    
    return render(request, 'orders/update_status.html', {'form': form, 'order': order})


@login_required
def my_orders(request):
    """
    View all orders for the current user
    """
    if request.user.is_freelancer():
        orders = Order.objects.filter(freelancer=request.user)
    else:
        orders = Order.objects.filter(client=request.user)
    
    context = {
        'orders': orders,
        'is_freelancer': request.user.is_freelancer(),
    }
    return render(request, 'orders/my_orders.html', context)
