from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Avg
from .models import Review
from .forms import ReviewForm
from orders.models import Order

@login_required
def create_review(request, order_id):
    """
    Create a review for a completed order
    """
    order = get_object_or_404(Order, id=order_id)
    
    # Only client can review
    if request.user != order.client:
        messages.error(request, 'Only the client can leave a review.')
        return redirect('home')
    
    # Check if order is completed
    if order.status != 'completed':
        messages.error(request, 'You can only review completed orders.')
        return redirect('orders:order_detail', order_id=order.id)
    
    # Check if review already exists
    if hasattr(order, 'review'):
        messages.error(request, 'You have already reviewed this order.')
        return redirect('orders:order_detail', order_id=order.id)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.order = order
            review.reviewer = request.user
            review.service = order.service
            review.freelancer = order.freelancer
            review.save()
            
            # Update freelancer rating
            freelancer_reviews = Review.objects.filter(freelancer=order.freelancer)
            avg_rating = freelancer_reviews.aggregate(Avg('rating'))['rating__avg']
            order.freelancer.average_rating = avg_rating or 0
            order.freelancer.total_reviews = freelancer_reviews.count()
            order.freelancer.save()
            
            # Update service rating
            service_reviews = Review.objects.filter(service=order.service)
            service_avg_rating = service_reviews.aggregate(Avg('rating'))['rating__avg']
            order.service.average_rating = service_avg_rating or 0
            order.service.total_reviews = service_reviews.count()
            order.service.save()
            
            messages.success(request, 'Review submitted successfully!')
            return redirect('services:service_detail', slug=order.service.slug)
    else:
        form = ReviewForm()
    
    return render(request, 'reviews/create_review.html', {'form': form, 'order': order})


def service_reviews(request, slug):
    """
    View all reviews for a service
    """
    from services.models import Service
    service = get_object_or_404(Service, slug=slug)
    reviews = service.reviews.all()
    
    context = {
        'service': service,
        'reviews': reviews,
    }
    return render(request, 'reviews/service_reviews.html', context)
