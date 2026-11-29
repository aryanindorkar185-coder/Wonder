from django.urls import path
from . import views
urlpatterns = [
 path("", views.home, name="home"),
 path("products/", views.products, name="products"),
 path("products/<int:product_id>/", views.product_detail, name="product_detail"),
 path("about/", views.about, name="about"),
 path("offers/", views.offers, name="offers"),
 path("login/", views.login_view, name="login"),
 path("signup/", views.signup, name="signup"),
 path("logout/", views.logout_view, name="logout"),
 path("bag/", views.bag, name="bag"),
 path("bag/add/<int:product_id>/", views.add_to_bag, name="add_to_bag"),
 path("bag/remove/<int:product_id>/", views.remove_from_bag, name="remove_from_bag"),
]
