
from django.contrib import admin
from .models import (
    SiteSettings,
    Activity,
    Project,
    GalleryItem,
    CommitteeMember,
    NewsPost,
    Donation,
    ContactMessage,
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_per_page = 20

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_per_page = 20
    date_hierarchy = "date"
    list_display = ("title", "date", "is_published")
    list_filter = ("is_published", "date")
    search_fields = ("title", "description")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_per_page = 20
    date_hierarchy = "start_date"
    list_display = ("title", "status", "start_date", "end_date", "is_published")
    list_filter = ("status", "is_published")
    search_fields = ("title", "description")
    prepopulated_fields = {"slug": ("title",)}


# =====================================
# GALLERY ITEM ADMIN
# =====================================

@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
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
            "description": "Enter a new album name or use an existing album name to group photos together."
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


@admin.register(CommitteeMember)
class CommitteeMemberAdmin(admin.ModelAdmin):
    list_per_page = 24
    ordering = ("group", "display_order", "name")
    list_editable = ("display_order", "is_published")
    list_display = ("name", "designation", "group", "display_order", "is_published")
    list_filter = ("group", "is_published")
    search_fields = ("name", "designation")


@admin.register(NewsPost)
class NewsPostAdmin(admin.ModelAdmin):
    list_per_page = 20
    date_hierarchy = "published_at"
    list_display = ("title", "published_at", "is_published")
    list_filter = ("is_published",)
    search_fields = ("title", "body")
    prepopulated_fields = {"slug": ("title",)}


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

    readonly_fields = ("receipt_no", "created_at", "verified_at")
    actions = ["mark_as_verified", "mark_as_rejected"]

    @admin.action(description="Mark selected contributions as verified")
    def mark_as_verified(self, request, queryset):
        from django.utils import timezone
        queryset.update(status="verified", verified_at=timezone.now())

    @admin.action(description="Mark selected contributions as rejected")
    def mark_as_rejected(self, request, queryset):
        queryset.update(status="rejected", verified_at=timezone.now())

    @admin.action(description="Mark selected contributions as rejected")
    def mark_as_rejected(self, request, queryset):
        queryset.update(status="rejected")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_per_page = 25
    date_hierarchy = "created_at"
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
