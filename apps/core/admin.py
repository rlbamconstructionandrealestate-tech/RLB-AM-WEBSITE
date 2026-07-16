from django.contrib import admin
from django.utils.html import format_html

from .models import (
    CompanyInformation,
    Statistic,
    WhyChooseUs,
    Testimonial,
)


@admin.register(CompanyInformation)
class CompanyInformationAdmin(admin.ModelAdmin):

    list_display = (
        "company_name",
        "city",
        "phone",
        "email",
    )

    search_fields = (
        "company_name",
        "city",
    )


@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "value",
        "order",
    )

    ordering = (
        "order",
    )


@admin.register(WhyChooseUs)
class WhyChooseUsAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "order",
    )

    ordering = (
        "order",
    )


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):

    list_display = (
        "client_name",
        "company",
        "rating",
        "featured",
        "photo_preview",
    )

    list_filter = (
        "featured",
        "rating",
    )

    search_fields = (
        "client_name",
        "company",
    )

    def photo_preview(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" width="60" style="border-radius:5px;">',
                obj.photo.url
            )
        return "-"

    photo_preview.short_description = "Photo"