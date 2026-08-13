from django.db import models


class HeroBanner(models.Model):
    image = models.ImageField(
        upload_to='hero/',
        help_text='Hero background image. Recommended aspect: 16:9, min 1600px wide.'
    )
    badge_text = models.CharField(
        max_length=60,
        blank=True,
        default='Artisan Cake Studio',
        help_text='Small label shown above the headline.'
    )
    headline = models.CharField(
        max_length=120,
        default="Welcome to Mena's Cakes"
    )
    subtext = models.CharField(
        max_length=255,
        blank=True,
        default='Handcrafted cakes baked with love for every celebration.'
    )
    is_active = models.BooleanField(
        default=True,
        help_text='Only one active banner is shown on the homepage.'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Hero Banners'

    def __str__(self):
        return self.headline