from django.views.generic import TemplateView, ListView, DetailView
from .models import Category, Product, ProductImage, About, Contact, SocialLinks

class HomeView(TemplateView):
    template_name = 'core/home.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['bestsellers'] = Product.objects.filter(is_active=True, is_bestseller=True)[:4]
        context['about_preview'] = About.objects.first()
        return context

class CatalogView(ListView):
    model = Product
    template_name = 'core/catalog.html'
    context_object_name = 'products'
    def get_queryset(self):
        q = Product.objects.filter(is_active=True)
        slug = self.kwargs.get('category_slug')
        return q.filter(category__slug=slug) if slug else q
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        if self.kwargs.get('category_slug'):
            context['current_category'] = Category.objects.filter(slug=self.kwargs.get('category_slug')).first()
        return context

class ProductDetailView(DetailView):
    model = Product
    template_name = 'core/product_detail.html'
    context_object_name = 'product'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_products'] = Product.objects.filter(category=self.object.category, is_active=True).exclude(id=self.object.id)[:4]
        return context

class GalleryView(ListView):
    model = ProductImage
    template_name = 'core/gallery.html'
    context_object_name = 'images'

class AboutView(TemplateView):
    template_name = 'core/about.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['about'] = About.objects.first()
        return context

class ContactView(TemplateView):
    template_name = 'core/contact.html'
