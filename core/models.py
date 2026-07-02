from django.db import models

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
