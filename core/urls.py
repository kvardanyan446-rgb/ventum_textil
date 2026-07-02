from django.urls import path
from . import views
app_name = 'core'
urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('catalog/', views.CatalogView.as_view(), name='catalog'),
    path('catalog/<slug:category_slug>/', views.CatalogView.as_view(), name='catalog_category'),
    path('product/<slug:slug>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('gallery/', views.GalleryView.as_view(), name='gallery'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('contact/', views.ContactView.as_view(), name='contact'),
]
