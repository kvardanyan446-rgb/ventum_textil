from django.contrib import admin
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
