from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Category, Review


def product_list(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    query = request.GET.get('q')
    if query:
        products = products.filter(name__icontains=query)

    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category__id=category_id)

    return render(request, 'products/product_list.html', {
        'products': products,
        'categories': categories,
        'query': query,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    reviews = product.reviews.all()
    user_review = None

    if request.user.is_authenticated:
        user_review = Review.objects.filter(product=product, user=request.user).first()

    return render(request, 'products/product_detail.html', {
        'product': product,
        'reviews': reviews,
        'user_review': user_review,
    })


@login_required
def add_review(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        rating = int(request.POST.get('rating'))
        title = request.POST.get('title', '')
        body = request.POST.get('body')

        review, created = Review.objects.get_or_create(
            product=product,
            user=request.user,
            defaults={'rating': rating, 'title': title, 'body': body}
        )
        if not created:
            messages.info(request, 'You already reviewed this product. Edit your review below.')
        else:
            messages.success(request, 'Your review has been submitted!')

    return redirect('product_detail', pk=pk)


@login_required
def edit_review(request, pk):
    product = get_object_or_404(Product, pk=pk)
    review = get_object_or_404(Review, product=product, user=request.user)

    if request.method == 'POST':
        review.rating = int(request.POST.get('rating'))
        review.title = request.POST.get('title', '')
        review.body = request.POST.get('body')
        review.save()
        messages.success(request, 'Your review has been updated!')

    return redirect('product_detail', pk=pk)


@login_required
def delete_review(request, pk):
    product = get_object_or_404(Product, pk=pk)
    Review.objects.filter(product=product, user=request.user).delete()
    messages.success(request, 'Your review has been deleted.')
    return redirect('product_detail', pk=pk)

def home(request):
    featured_products = Product.objects.filter(is_featured=True)[:6]
    categories = Category.objects.all()
    return render(request, 'products/home.html', {
        'featured_products': featured_products,
        'categories': categories,
    })