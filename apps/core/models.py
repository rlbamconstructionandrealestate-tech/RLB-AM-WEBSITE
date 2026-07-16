from django.db import models


class CompanyInformation(models.Model):
    company_name = models.CharField(max_length=200)
    slogan = models.CharField(max_length=300)

    short_description = models.TextField()

    about = models.TextField()

    mission = models.TextField()

    vision = models.TextField()

    years_experience = models.PositiveIntegerField(default=1)

    email = models.EmailField()

    phone = models.CharField(max_length=50)

    whatsapp = models.CharField(max_length=50)

    address = models.CharField(max_length=255)

    city = models.CharField(max_length=100, default="Dodoma")

    country = models.CharField(max_length=100, default="Tanzania")

    hero_image = models.ImageField(
        upload_to="company/hero/",
        blank=True,
        null=True
    )

    logo = models.ImageField(
        upload_to="company/logo/",
        blank=True,
        null=True
    )

    facebook = models.URLField(blank=True)

    instagram = models.URLField(blank=True)

    linkedin = models.URLField(blank=True)

    youtube = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Company Information"
        verbose_name_plural = "Company Information"

    def __str__(self):
        return self.company_name


class Statistic(models.Model):

    title = models.CharField(max_length=100)

    value = models.PositiveIntegerField()

    icon = models.CharField(
        max_length=100,
        help_text="Font Awesome class e.g. fa-truck"
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class WhyChooseUs(models.Model):

    title = models.CharField(max_length=150)

    description = models.TextField()

    icon = models.CharField(max_length=100)

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class Testimonial(models.Model):

    client_name = models.CharField(max_length=150)

    company = models.CharField(max_length=150, blank=True)

    position = models.CharField(max_length=150, blank=True)

    photo = models.ImageField(
        upload_to="testimonials/",
        blank=True,
        null=True
    )

    message = models.TextField()

    rating = models.PositiveSmallIntegerField(default=5)

    featured = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.client_name