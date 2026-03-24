from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Avg
from django.utils.text import slugify
from .models import Service, ServiceImage, Category
from .forms import ServiceForm, ServiceImageForm, ServiceFilterForm
from orders.models import Order

def home(request):
    """
    Home page with featured services
    """
    categories = Category.objects.all()
    services = Service.objects.filter(status='active').order_by('-created_at')
    featured_services = services.filter(is_featured=True)[:6]
    latest_services = services[:12]
    
    context = {
        'categories': categories,
        'featured_services': featured_services,
        'latest_services': latest_services,
    }
    return render(request, 'services/home.html', context)


def service_list(request):
    """
    Service listing page with search and filtering
    """
    services = Service.objects.filter(status='active')
    categories = Category.objects.all()
    form = ServiceFilterForm(request.GET or None)
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        services = services.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Category filter
    category_id = request.GET.get('category')
    if category_id:
        services = services.filter(category_id=category_id)
    
    # Price filter
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        services = services.filter(price__gte=min_price)
    if max_price:
        services = services.filter(price__lte=max_price)
    
    # Rating filter
    rating = request.GET.get('rating')
    if rating:
        services = services.filter(average_rating__gte=rating)
    
    # Sorting
    sort = request.GET.get('sort', '-created_at')
    services = services.order_by(sort)
    
    # Pagination
    paginator = Paginator(services, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'services': page_obj.object_list,
        'categories': categories,
        'form': form,
        'search_query': search_query,
    }
    return render(request, 'services/service_list.html', context)


def service_detail(request, slug):
    """
    Service detail page
    """
    service = get_object_or_404(Service, slug=slug, status='active')
    images = service.images.all()
    reviews = service.reviews.all()
    
    context = {
        'service': service,
        'images': images,
        'reviews': reviews,
        'is_owner': request.user == service.freelancer if request.user.is_authenticated else False,
    }
    return render(request, 'services/service_detail.html', context)


@login_required
def create_service(request):
    """
    Create a new service
    """
    if not request.user.is_freelancer():
        messages.error(request, 'Only freelancers can create services.')
        return redirect('home')
    
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            service = form.save(commit=False)
            service.freelancer = request.user
            service.slug = slugify(service.title)
            service.save()
            messages.success(request, 'Service created successfully!')
            return redirect('services:service_detail', slug=service.slug)
    else:
        form = ServiceForm()
    
    return render(request, 'services/create_service.html', {'form': form})


@login_required
def edit_service(request, slug):
    """
    Edit a service
    """
    service = get_object_or_404(Service, slug=slug)
    
    if request.user != service.freelancer:
        messages.error(request, 'You do not have permission to edit this service.')
        return redirect('services:service_detail', slug=slug)
    
    if request.method == 'POST':
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            messages.success(request, 'Service updated successfully!')
            return redirect('services:service_detail', slug=service.slug)
    else:
        form = ServiceForm(instance=service)
    
    return render(request, 'services/edit_service.html', {'form': form, 'service': service})


@login_required
def delete_service(request, slug):
    """
    Delete a service
    """
    service = get_object_or_404(Service, slug=slug)
    
    if request.user != service.freelancer:
        messages.error(request, 'You do not have permission to delete this service.')
        return redirect('services:service_detail', slug=slug)
    
    if request.method == 'POST':
        service.delete()
        messages.success(request, 'Service deleted successfully!')
        return redirect('users:dashboard')
    
    return render(request, 'services/delete_service.html', {'service': service})


@login_required
def upload_service_image(request, slug):
    """
    Upload images for a service
    """
    service = get_object_or_404(Service, slug=slug)
    
    if request.user != service.freelancer:
        messages.error(request, 'You do not have permission to upload images for this service.')
        return redirect('services:service_detail', slug=slug)
    
    if request.method == 'POST':
        form = ServiceImageForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.save(commit=False)
            image.service = service
            image.save()
            messages.success(request, 'Image uploaded successfully!')
            return redirect('services:edit_service', slug=slug)
    else:
        form = ServiceImageForm()
    
    return render(request, 'services/upload_image.html', {'form': form, 'service': service})
