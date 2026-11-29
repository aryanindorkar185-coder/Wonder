from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Product

SEED = [
 ("Oversized Graphic Tee", "Men", 699, 1299, "#e7d2bd", "#30251f", "BESTSELLER", "A soft, relaxed cotton tee with a bold original graphic."),
 ("Everyday Essential Tee", "Women", 499, 999, "#c9d8d3", "#243c36", "NEW DROP", "A clean everyday fit made for repeat wear."),
 ("Weekend Club Hoodie", "Men", 1199, 1999, "#c9c7d9", "#2c2944", "TRENDING", "A cosy brushed-fleece layer for laid-back weekends."),
 ("Play More Oversized Tee", "Women", 699, 1299, "#e7c9cb", "#692f3b", "HOT", "Easy oversized comfort with a playful front print."),
 ("Graphic Cotton Shirt", "Men", 799, 1499, "#d5d1bd", "#464530", "JUST IN", "A breathable cotton staple with a relaxed silhouette."),
 ("Daily Dose Tote", "Accessories", 399, 799, "#e1c8a5", "#4c3725", "BUDGET PICK", "A roomy everyday carryall for your essentials."),
 ("Minimal Logo Sweatshirt", "Women", 999, 1799, "#ced3db", "#313846", "LIMITED", "A minimal layer that works from campus to coffee runs."),
 ("Chill Mode Joggers", "Men", 899, 1599, "#c9c5bd", "#393633", "POPULAR", "Soft, easy-fit joggers built for all-day comfort."),
]
def ensure_products():
    if not Product.objects.exists():
        Product.objects.bulk_create([Product(name=n,category=c,price=p,original_price=o,color=co,accent=a,label=l,description=d) for n,c,p,o,co,a,l,d in SEED])
def home(request):
    ensure_products()
    return render(request,"store/home.html",{"products":Product.objects.filter(is_featured=True)[:4]})
def products(request):
    ensure_products()
    category=request.GET.get("category","")
    query=request.GET.get("q","").strip()
    qs=Product.objects.all()
    if category in {"Men","Women","Accessories"}: qs=qs.filter(category=category)
    if query: qs=qs.filter(name__icontains=query)
    return render(request,"store/products.html",{"products":qs,"category":category,"query":query})
def product_detail(request,product_id):
    ensure_products()
    product=get_object_or_404(Product,pk=product_id)
    related=Product.objects.exclude(pk=product.pk).filter(category=product.category)[:3]
    return render(request,"store/product_detail.html",{"product":product,"related":related})
def about(request): return render(request,"store/about.html")
def offers(request):
    ensure_products()
    return render(request,"store/offers.html",{"products":Product.objects.all()[:4]})
def login_view(request):
    if request.user.is_authenticated: return redirect("home")
    form=AuthenticationForm(request, data=request.POST or None)
    if request.method=="POST" and form.is_valid():
        login(request,form.get_user()); messages.success(request,"You are now logged in."); return redirect("home")
    return render(request,"store/login.html",{"form":form})
def signup(request):
    if request.user.is_authenticated: return redirect("home")
    form=UserCreationForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        user=form.save(); login(request,user); messages.success(request,"Your account is ready."); return redirect("home")
    return render(request,"store/signup.html",{"form":form})
@require_POST
def logout_view(request): logout(request); messages.info(request,"You have been logged out."); return redirect("home")
def bag(request):
    ensure_products()
    ids=request.session.get("bag",[])
    items=list(Product.objects.filter(id__in=ids))
    return render(request,"store/bag.html",{"items":items,"total":sum(p.price for p in items)})
@require_POST
def add_to_bag(request,product_id):
    ensure_products(); get_object_or_404(Product,pk=product_id)
    bag=request.session.get("bag",[]); bag.append(product_id); request.session["bag"]=bag
    messages.success(request,"Added to your bag."); return redirect(request.POST.get("next") or "bag")
@require_POST
def remove_from_bag(request,product_id):
    bag=request.session.get("bag",[])
    if product_id in bag: bag.remove(product_id)
    request.session["bag"]=bag; messages.info(request,"Item removed from your bag."); return redirect("bag")
