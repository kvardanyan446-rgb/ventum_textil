import os

# 1. Ստեղծում ենք թղթապանակների կառուցվածքը
os.makedirs("ventum_project", exist_ok=True)
os.makedirs(os.path.join("core", "static", "css"), exist_ok=True)
os.makedirs(os.path.join("core", "static", "js"), exist_ok=True)
os.makedirs(os.path.join("core", "templates", "core"), exist_ok=True)

# 2. Գրում ենք manage.py ֆայլը
with open("manage.py", "w", encoding="utf-8") as f:
    f.write("""#!/usr/bin/env python
import os
import sys
def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ventum_project.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError("Couldn't import Django.") from exc
    execute_from_command_line(sys.argv)
if __name__ == '__main__':
    main()
""")

# 3. Գրում ենք ventum_project/settings.py
with open(os.path.join("ventum_project", "settings.py"), "w", encoding="utf-8") as f:
    f.write("""import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-ventum-textile-luxury-secret-key'
DEBUG = True
ALLOWED_HOSTS = []
INSTALLED_APPS = [
    'django.contrib.admin', 'django.contrib.auth', 'django.contrib.contenttypes',
    'django.contrib.sessions', 'django.contrib.messages', 'django.contrib.staticfiles', 'core',
]
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware', 'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware', 'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware', 'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
ROOT_URLCONF = 'ventum_project.urls'
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates', 'DIRS': [], 'APP_DIRS': True,
    'OPTIONS': {'context_processors': [
        'django.template.context_processors.debug', 'django.template.context_processors.request',
        'django.contrib.auth.context_processors.auth', 'django.contrib.messages.context_processors.messages',
        'core.context_processors.global_info',
    ]},
}]
DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': BASE_DIR / 'db.sqlite3'}}
LANGUAGE_CODE = 'hy'
TIME_ZONE = 'Asia/Yerevan'
USE_I18N = True
USE_TZ = True
STATIC_URL = 'static/'
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
""")

# 4. Գրում ենք ventum_project/urls.py
with open(os.path.join("ventum_project", "urls.py"), "w", encoding="utf-8") as f:
    f.write("""from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
""")

# 5. Գրում ենք core/models.py
with open(os.path.join("core", "models.py"), "w", encoding="utf-8") as f:
    f.write("""from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Կատեգորիայի Անուն")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    image = models.ImageField(upload_to='categories/', verbose_name="Գլխավոր Նկար")
    class Meta:
        verbose_name = "Կատեգորիա"
        verbose_name_plural = "Կատեգորիաներ"
    def __str__(self): return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="Կատեգորիա")
    title = models.CharField(max_length=200, verbose_name="Ապրանքի Անուն")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    main_image = models.ImageField(upload_to='products/', verbose_name="Գլխավոր Նկար")
    description = models.TextField(verbose_name="Նկարագրություն")
    available_colors = models.CharField(max_length=250, verbose_name="Հասանելի Գույներ", help_text="Ստորակետով բաժանված")
    sizes = models.CharField(max_length=250, verbose_name="Չափսեր", help_text="Ստորակետով բաժանված")
    is_active = models.BooleanField(default=True, verbose_name="Ակտիվ")
    is_bestseller = models.BooleanField(default=False, verbose_name="Bestseller")
    is_new = models.BooleanField(default=False, verbose_name="Նորույթ")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name = "Ապրանք"
        verbose_name_plural = "Ապրանքներ"
    def __str__(self): return self.title
    def get_colors_list(self): return [c.strip() for c in self.available_colors.split(',') if c.strip()]
    def get_sizes_list(self): return [s.strip() for s in self.sizes.split(',') if s.strip()]

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='gallery')
    image = models.ImageField(upload_to='products/gallery/')

class About(models.Model):
    title = models.CharField(max_length=200, default="Մեր Մասին")
    main_text = models.TextField()
    production_text = models.TextField()
    quality_text = models.TextField()
    image = models.ImageField(upload_to='about/')

class Contact(models.Model):
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    working_hours = models.CharField(max_length=150)
    google_map_iframe = models.TextField()

class SocialLinks(models.Model):
    instagram = models.URLField(blank=True, null=True)
    facebook = models.URLField(blank=True, null=True)
    tiktok = models.URLField(blank=True, null=True)
    whatsapp = models.URLField(blank=True, null=True)
""")

# 6. Գրում ենք core/admin.py
with open(os.path.join("core", "admin.py"), "w", encoding="utf-8") as f:
    f.write("""from django.contrib import admin
from .models import Category, Product, ProductImage, About, Contact, SocialLinks

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_active', 'is_bestseller', 'is_new')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ProductImageInline]

admin.site.register(About)
admin.site.register(Contact)
admin.site.register(SocialLinks)
""")

# 7. Գրում ենք core/context_processors.py
with open(os.path.join("core", "context_processors.py"), "w", encoding="utf-8") as f:
    f.write("""from .models import Contact, SocialLinks, Category
def global_info(request):
    return {
        'global_contact': Contact.objects.first(),
        'global_socials': SocialLinks.objects.first(),
        'global_categories': Category.objects.all(),
    }
""")

# 8. Գրում ենք core/urls.py
with open(os.path.join("core", "urls.py"), "w", encoding="utf-8") as f:
    f.write("""from django.urls import path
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
""")

# 9. Գրում ենք core/views.py
with open(os.path.join("core", "views.py"), "w", encoding="utf-8") as f:
    f.write("""from django.views.generic import TemplateView, ListView, DetailView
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
""")

# 10. Գրում ենք HTML Template-ները
base_html = """<!DOCTYPE html>
{% load static %}
<html lang="hy">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ventum Textile</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500&family=Playfair+Display:wght@400;600&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
</head>
<body>
    <header>
        <nav class="nav-container">
            <a href="{% url 'core:home' %}" class="logo">Ventum Textile</a>
            <ul class="nav-links">
                <li><a href="{% url 'core:home' %}">Գլխավոր</a></li>
                <li><a href="{% url 'core:catalog' %}">Կատալոգ</a></li>
                <li><a href="{% url 'core:gallery' %}">Պատկերասրահ</a></li>
                <li><a href="{% url 'core:about' %}">Մեր Մասին</a></li>
                <li><a href="{% url 'core:contact' %}">Կապ</a></li>
            </ul>
        </nav>
    </header>
    <main>{% block content %}{% endblock %}</main>
    <footer class="footer">
        <div class="footer-grid">
            <div>
                <h3 class="logo" style="color:#fff;">Ventum Textile</h3>
                <p>Modern Luxury UI Minimalist Design</p>
            </div>
            <div>
                <h3>Արագ Հղումներ</h3>
                <ul class="footer-links">
                    <li><a href="{% url 'core:catalog' %}">Կատալոգ</a></li>
                    <li><a href="{% url 'core:about' %}">Մեր Մասին</a></li>
                </ul>
            </div>
            <div>
                <h3>Կապ</h3>
                {% if global_contact %}
                    <p>{{ global_contact.address }}</p>
                    <p>{{ global_contact.phone }}</p>
                {% endif %}
            </div>
        </div>
    </footer>
</body>
</html>"""

home_html = """{% extends 'core/base.html' %}
{% block content %}
<section class="hero">
    <div class="hero-content">
        <h1>Ventum Textile</h1>
        <a href="{% url 'core:catalog' %}" class="btn btn-white">Դիտել կատալոգը</a>
    </div>
</section>
<section class="section-container">
    <h2 class="section-title">Կատեգորիաներ</h2>
    <div class="categories-grid">
        {% for cat in global_categories %}
        <a href="{% url 'core:catalog_category' cat.slug %}" class="category-card">
            <img src="{{ cat.image.url }}">
            <div class="category-overlay"><h3>{{ cat.name }}</h3></div>
        </a>
        {% endfor %}
    </div>
</section>
{% endblock %}"""

catalog_html = """{% extends 'core/base.html' %}
{% block content %}
<div class="catalog-header"><h1>Կատալոգ</h1></div>
<div class="catalog-container">
    <aside class="sidebar">
        <h3>Բաժիններ</h3>
        <ul>
            {% for cat in categories %}
            <li><a href="{% url 'core:catalog_category' cat.slug %}">{{ cat.name }}</a></li>
            {% endfor %}
        </ul>
    </aside>
    <div class="catalog-main">
        <div class="products-grid">
            {% for prod in products %}
            <div class="product-card">
                <div class="product-img-container"><img src="{{ prod.main_image.url }}"></div>
                <h3>{{ prod.title }}</h3>
                <a href="{% url 'core:product_detail' prod.slug %}" class="btn-view">Դիտել</a>
            </div>
            {% endfor %}
        </div>
    </div>
</div>
{% endblock %}"""

product_detail_html = """{% extends 'core/base.html' %}
{% block content %}
<section class="product-detail-container">
    <div class="main-detail-img"><img src="{{ product.main_image.url }}"></div>
    <div class="product-detail-info">
        <h1>{{ product.title }}</h1>
        <p>{{ product.description }}</p>
        <div class="order-contact-buttons">
            <h3>Կապ հաստատել պատվերի համար</h3>
            <a href="{{ global_socials.whatsapp }}" class="social-btn wa">WhatsApp</a>
            <a href="{{ global_socials.instagram }}" class="social-btn ig">Instagram</a>
        </div>
    </div>
</section>
{% endblock %}"""

style_css = """
:root { --primary: #0a0f1d; --accent: #c29b68; --bg-light: #fbfbfd; --text-dark: #1c1c24; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Inter', sans-serif; background: var(--bg-light); color: var(--text-dark); }
.nav-container { max-width: 1300px; margin: 0 auto; padding: 20px; display: flex; justify-content: space-between; }
.logo { font-family: 'Playfair Display', serif; font-size: 24px; text-transform: uppercase; letter-spacing: 2px; }
.nav-links { display: flex; list-style: none; gap: 20px; }
.hero { height: 80vh; background: #0a0f1d; display: flex; align-items: center; justify-content: center; color: #fff; }
.btn { padding: 10px 20px; background: #fff; color: #000; text-transform: uppercase; }
.categories-grid, .products-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; padding: 20px; }
.category-card, .product-card { border: 1px solid #eee; position: relative; overflow: hidden; background: #fff;}
.category-card img, .product-card img { width: 100%; height: 300px; object-fit: cover; }
.footer { background: var(--primary); color: #fff; padding: 40px; margin-top: 40px; }
.footer-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; }
.catalog-container { display: grid; grid-template-columns: 200px 1fr; gap: 20px; max-width: 1300px; margin: 0 auto; }
.product-detail-container { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; max-width: 1200px; margin: 40px auto; }
.social-btn { display: inline-block; padding: 10px; color: #fff; margin-right: 10px; background: #25D366; }
"""

with open(os.path.join("core", "templates", "core", "base.html"), "w", encoding="utf-8") as f: f.write(base_html)
with open(os.path.join("core", "templates", "core", "home.html"), "w", encoding="utf-8") as f: f.write(home_html)
with open(os.path.join("core", "templates", "core", "catalog.html"), "w", encoding="utf-8") as f: f.write(catalog_html)
with open(os.path.join("core", "templates", "core", "product_detail.html"), "w", encoding="utf-8") as f: f.write(product_detail_html)
# Մյուս դատարկ էջերը սխալներից խուսափելու համար
for page in ["gallery.html", "about.html", "contact.html"]:
    with open(os.path.join("core", "templates", "core", page), "w", encoding="utf-8") as f: f.write("{% extends 'core/base.html' %}{% block content %}<h1>Պատրաստվում է</h1>{% endblock %}")

with open(os.path.join("core", "static", "css", "style.css"), "w", encoding="utf-8") as f: f.write(style_css)
with open(os.path.join("core", "static", "js", "main.js"), "w", encoding="utf-8") as f: f.write("console.log('Ventum Textile loaded');")
open(os.path.join("ventum_project", "__init__.py"), "w").close()
open(os.path.join("core", "__init__.py"), "w").close()

print("🎯 Հրաշալի է: Բոլոր ֆայլերը հաջողությամբ ստեղծվեցին:")