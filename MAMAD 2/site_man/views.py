from .cart import Cart
from django.shortcuts import render
from .models import stock , Review
from .forms import prodacts_form
from django.shortcuts import render , get_object_or_404 , redirect
from django.contrib import  messages
from django.contrib.auth.decorators import login_required
from .forms  import ReviewForm 
from django.db.models import Avg, Count



def product_list(request):
    products = stock.objects.all()
    q = request.GET.get('q')

    if q is not None:
         products = products.filter(name__icontains=q)

    return render(request, 'product_list.html', {
        'products': products
    })

def about_us(request):

        return render(request, 'about_us.html', {
    })

def product_detail(request, pk):

    product = get_object_or_404(stock, pk=pk)

    review_stats = product.reviews.aggregate(
        average=Avg('rating'),
        total=Count('id')
    )

    products = stock.objects.filter(
        status='1'
    ).exclude(
        pk=pk
    )

    return render(request, 'detail.html', {
        'product': product,
        'products': products,
        'average_rating': review_stats['average'],
        'total_reviews': review_stats['total'],
    })




def delivery(request):
    return render(request, 'delivery.html')




@login_required(login_url='login')
def product_list_delete_and_edit(request):
    products = stock.objects.all()
    q = request.GET.get('q')

    if q is not None:
         products = products.filter(name__icontains=q)
    

    return render(request, 'product_list_delete_and_edit.html', {
        'products': products
    })


# --------------------------------

@login_required(login_url='login')
def create(request):
    if request.method == "POST":
        form = prodacts_form(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "created")
            return redirect("products")
    else:
        form = prodacts_form()

    return render(request, "create.html", {"form": form})

# --------------------------------
 



@login_required(login_url='login')
def a_delete_2(request, pk):
    product = get_object_or_404(stock, pk=pk)

    if request.method == "POST":
        try:
            product.delete()
            messages.success(request, "deleted")
            return redirect("products")

        except Exception:
            messages.error(request, "delete na")

    return render(request, "delete.html", {"delete": product})

# --------------------------------

@login_required(login_url='login')
def edit(request, pk):
    edit = get_object_or_404(stock, pk=pk)

    if request.method == "POST":
        form = prodacts_form(request.POST, request.FILES, instance=edit)

        if form.is_valid():
            form.save()
            messages.success(request, "edited")
            return redirect("products")

    form = prodacts_form(instance=edit)
    return render(request, "edit.html", {"form": form, "pk": edit.pk})

@login_required(login_url='login')
def add_to_cart(request, product_id):
    product = get_object_or_404(stock, id=product_id)

    cart = Cart(request)
    cart.add(product)

    return redirect('products')

@login_required(login_url='login')
def cart_detail(request):
    cart = Cart(request)

    return render(request, 'cart_detail.html', {
        'cart': cart
    })

@login_required(login_url='login')
def remove_from_cart(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(stock, id=product_id)

        cart = Cart(request)
        cart.remove(product)

    return redirect('cart_detail')


@login_required(login_url='login')
def add_review(request, product_id):

    product = get_object_or_404(stock, id=product_id)

    review = Review.objects.filter(
        product=product,
        user=request.user
    ).first()

    if request.method == 'POST':

        form = ReviewForm(request.POST, instance=review)

        if form.is_valid():
            new_review = form.save(commit=False)
            new_review.product = product
            new_review.user = request.user
            new_review.save()

            return redirect('product_detail', pk=product.id)

    else:
        form = ReviewForm(instance=review)

    return render(request, 'add_review.html', {
        'form': form,
        'product': product
    })
     