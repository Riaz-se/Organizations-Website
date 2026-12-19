from django.contrib import admin
from django import forms
from django.utils.html import format_html, format_html_join
from django.utils import timezone

from .models import (
    GalleryItem,
    SiteSettings,
    Activity,
    Project,
    CommitteeMember,
    NewsPost,
    Donation,
    ContactMessage,
    HeroSlide,
)

# =====================================
# GALLERY TITLE AUTOCOMPLETE WIDGET
# =====================================

class GalleryTitleWidget(forms.TextInput):

    def __init__(self, *args, **kwargs):
        self.suggestions = []
        super().__init__(*args, **kwargs)

    def render(self, name, value, attrs=None, renderer=None):

        input_html = super().render(
            name,
            value,
            attrs,
            renderer
        )

        options = format_html_join(
            "",
            '<option value="{}"></option>',
            ((title,) for title in self.suggestions)
        )

        return format_html(
            '{}<datalist id="gallery-title-suggestions">{}</datalist>',
            input_html,
            options
        )


# =====================================
# GALLERY DATE AUTOCOMPLETE WIDGET
# =====================================

class GalleryDateWidget(forms.DateInput):

    def __init__(self, *args, **kwargs):
        self.suggestions = []
        super().__init__(*args, **kwargs)

    def render(self, name, value, attrs=None, renderer=None):

        input_html = super().render(
            name,
            value,
            attrs,
            renderer
        )

        options = format_html_join(
            "",
            '<option value="{}"></option>',
            ((date,) for date in self.suggestions)
        )

        return format_html(
            '{}<datalist id="gallery-date-suggestions">{}</datalist>',
            input_html,
            options
        )


# =====================================
# GALLERY ITEM ADMIN FORM
# =====================================

class GalleryItemAdminForm(forms.ModelForm):

    class Meta:
        model = GalleryItem
        fields = "__all__"

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        # ----------------------------------
        # TITLE AUTOCOMPLETE
        # ----------------------------------

        titles = (
            GalleryItem.objects
            .exclude(title="")
            .exclude(title__isnull=True)
            .values_list("title", flat=True)
            .distinct()
            .order_by("title")
        )

        title_widget = GalleryTitleWidget(
            attrs={
                "list": "gallery-title-suggestions",
                "placeholder": "Enter or select an existing title",
                "class": "vTextField",
            }
        )

        title_widget.suggestions = list(titles)

        self.fields["title"].widget = title_widget

        # ----------------------------------
        # MEDIA TYPE DROPDOWN
        # ----------------------------------

        self.fields["media_type"].widget = forms.Select(
            choices=self.fields["media_type"].choices,
            attrs={
                "class": "vSelectField",
            }
        )

        # ----------------------------------
        # PREVIOUS DATE SUGGESTIONS
        # ----------------------------------

        dates = (
            GalleryItem.objects
            .values_list("date", flat=True)
            .distinct()
            .order_by("-date")
        )

        date_suggestions = [
            date.isoformat()
            for date in dates
        ]

        date_widget = GalleryDateWidget(
            format="%Y-%m-%d",
            attrs={
                "type": "date",
                "list": "gallery-date-suggestions",
                "class": "vDateField",
            }
        )

        date_widget.suggestions = date_suggestions

        self.fields["date"].widget = date_widget
# =====================================
# SITE SETTINGS ADMIN
# =====================================

@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):

    list_per_page = 20

    ordering = ("display_order", "id")

    list_display = (
        "title",
        "image",
        "display_order",
        "is_published",
        "created_at",
    )

    list_editable = (
        "display_order",
        "is_published",
    )

    list_filter = (
        "is_published",
    )

    search_fields = (
        "title",
    )

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):

    list_per_page = 20

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()


# =====================================
# ACTIVITY ADMIN
# =====================================

@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):

    list_per_page = 20
    date_hierarchy = "date"

    list_display = (
        "title",
        "date",
        "is_published",
    )

    list_filter = (
        "is_published",
        "date",
    )

    search_fields = (
        "title",
        "description",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }


# =====================================
# PROJECT ADMIN
# =====================================

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_per_page = 20
    date_hierarchy = "start_date"

    list_display = (
        "title",
        "status",
        "start_date",
        "end_date",
        "is_published",
    )

    list_filter = (
        "status",
        "is_published",
    )

    search_fields = (
        "title",
        "description",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }


# =====================================
# GALLERY ITEM ADMIN
# =====================================

@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):

    form = GalleryItemAdminForm 
    class Media:
        css = {
            "all": ("admin/css/gallery_admin.css",)
        }

    list_per_page = 24
    date_hierarchy = "date"

    list_display = (
        "title",
        "album",
        "media_type",
        "category",
        "date",
        "is_published",
    )

    list_filter = (
        "media_type",
        "album",
        "category",
        "is_published",
    )

    search_fields = (
        "title",
        "description",
        "album",
    )

    fieldsets = (

        ("Album Information", {
            "fields": ("album",),
            "description": (
                "Enter a new album name or use an "
                "existing album name to group photos together."
            )
        }),

        ("Media Information", {
            "fields": (
                "title",
                "description",
                "media_type",
                "image",
                "video_url",
            )
        }),

        ("Additional Information", {
            "fields": (
                "category",
                "date",
                "is_published",
            )
        }),

    )


# =====================================
# COMMITTEE MEMBER ADMIN
# =====================================

@admin.register(CommitteeMember)
class CommitteeMemberAdmin(admin.ModelAdmin):

    list_per_page = 24

    ordering = ("id",)

    list_editable = (
        "display_order",
        "is_published",
    )

    list_display = (
        "name",
        "designation",
        "group",
        "display_order",
        "is_published",
    )

    list_filter = (
        "group",
        "is_published",
    )

    search_fields = (
        "name",
        "designation",
    )


# =====================================
# NEWS POST ADMIN
# =====================================

@admin.register(NewsPost)
class NewsPostAdmin(admin.ModelAdmin):

    list_per_page = 20
    date_hierarchy = "published_at"

    list_display = (
        "title",
        "published_at",
        "is_published",
    )

    list_filter = (
        "is_published",
    )

    search_fields = (
        "title",
        "body",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }


# =====================================
# DONATION ADMIN
# =====================================

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):

    list_per_page = 25
    date_hierarchy = "created_at"

    list_display = (
        "receipt_no",
        "donor_name",
        "contribution_type",
        "amount",
        "payment_method",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "contribution_type",
        "payment_method",
        "created_at",
    )

    search_fields = (
        "receipt_no",
        "donor_name",
        "email",
        "transaction_id",
    )

    readonly_fields = (
        "receipt_no",
        "created_at",
        "verified_at",
    )

    actions = [
        "mark_as_verified",
        "mark_as_rejected",
    ]

    @admin.action(
        description="Mark selected contributions as verified"
    )
    def mark_as_verified(self, request, queryset):

        queryset.update(
            status="verified",
            verified_at=timezone.now()
        )

    @admin.action(
        description="Mark selected contributions as rejected"
    )
    def mark_as_rejected(self, request, queryset):

        queryset.update(
            status="rejected",
            verified_at=None
        )


# =====================================
# CONTACT MESSAGE ADMIN
# =====================================

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):

    list_per_page = 25
    date_hierarchy = "created_at"

    list_display = (
        "name",
        "email",
        "subject",
        "created_at",
        "is_read",
    )

    list_filter = (
        "is_read",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "subject",
        "message",
    )