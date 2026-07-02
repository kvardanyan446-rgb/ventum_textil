from .models import Contact, SocialLinks, Category
def global_info(request):
    return {
        'global_contact': Contact.objects.first(),
        'global_socials': SocialLinks.objects.first(),
        'global_categories': Category.objects.all(),
    }
