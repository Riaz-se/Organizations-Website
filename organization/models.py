from django.db import models
from django.utils import timezone
from django.utils.text import slugify
import uuid

class SiteSettings(models.Model):
    organization_name = models.CharField(max_length=200, default="Alokito Pombaish Social Organization")
    tagline = models.CharField(max_length=255, blank=True, default="Together for a brighter tomorrow")
    about_short = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    facebook_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    logo = models.ImageField(upload_to="site/", blank=True, null=True)
    bank_name = models.CharField(max_length=150, blank=True)
    bank_account_name = models.CharField(max_length=150, blank=True)
    bank_account_number = models.CharField(max_length=100, blank=True)
    bank_branch = models.CharField(max_length=150, blank=True)
    bkash_number = models.CharField(max_length=40, blank=True)
    nagad_number = models.CharField(max_length=40, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.organization_name

    class Meta:
        verbose_name = "Website settings"
        verbose_name_plural = "Website settings"

class HeroSlide(models.Model):
    title = models.CharField(
        max_length=150,
        blank=True,
        help_text="Optional image title"
    )

    image = models.ImageField(
        upload_to="hero/",
    )

    display_order = models.PositiveIntegerField(
        default=0,
        help_text="Lower number appears first"
    )

    is_published = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or f"Hero Slide {self.id}"

    class Meta:
        ordering = ["display_order", "id"]
        verbose_name = "Hero Slide"
        verbose_name_plural = "Hero Slides"        

class Activity(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    summary = models.CharField(max_length=300, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="activities/", blank=True, null=True)
    date = models.DateField(default=timezone.now)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title) or str(uuid.uuid4())[:8]
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-date"]

class Project(models.Model):
    STATUS_CHOICES = [("ongoing", "Ongoing"), ("completed", "Completed")]
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    summary = models.CharField(max_length=300, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="ongoing")
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title) or str(uuid.uuid4())[:8]
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-created_at"]



class GalleryItem(models.Model):
    TYPE_CHOICES = [
        ("photo", "Photo"),
        ("video", "Video"),
    ]

    album = models.CharField(
        max_length=200,
        blank=True,
        default="",
        db_index=True,
        help_text="Enter an album name. Use the same name for photos belonging to the same album."
    )

    album_date = models.DateField(
        null=True,
        blank=True,
        help_text="Enter the album date. Use the same date for all photos in the same album."
    )

    title = models.CharField(
        max_length=200,
        blank=True,
        default=""
    )

    description = models.TextField(
        blank=True
    )

    media_type = models.CharField(
        max_length=10,
        choices=TYPE_CHOICES,
        default="photo"
    )

    image = models.ImageField(
        upload_to="gallery/",
        blank=True,
        null=True
    )

    video_url = models.URLField(
        blank=True,
        help_text="Use a YouTube video URL for video items."
    )

    category = models.CharField(
        max_length=100,
        blank=True,
        default="General"
    )

    date = models.DateField(
        default=timezone.now,
        help_text="Date of the individual photo or video."
    )

    is_published = models.BooleanField(
        default=True
    )

    def __str__(self):
        if self.album:
            return f"{self.album} - {self.title}"
        return self.title

    class Meta:
        ordering = ["-date", "-id"]
        verbose_name = "Gallery Item"
        verbose_name_plural = "Gallery Items"


class CommitteeMember(models.Model):
    GROUP_CHOICES = [
        ("advisor", "Advisor"),
        ("executive", "Executive Member"),
        ("committee", "Committee Member"),
    ]

    name = models.CharField(max_length=150)
    designation = models.CharField(max_length=150)
    group = models.CharField(
        max_length=20,
        choices=GROUP_CHOICES,
        default="executive"
    )
    bio = models.TextField(blank=True)
    photo = models.ImageField(
        upload_to="committee/",
        blank=True,
        null=True
    )
    display_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.designation}"

    class Meta:
        ordering = ["id"]

class NewsPost(models.Model):
    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    summary = models.CharField(max_length=300, blank=True)
    body = models.TextField(blank=True)
    image = models.ImageField(upload_to="news/", blank=True, null=True)

    external_url = models.URLField(
        blank=True,
        verbose_name="External News Link",
        help_text="Paste the original news article URL (optional)."
    )

    published_at = models.DateTimeField(default=timezone.now)
    is_published = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title) or str(uuid.uuid4())[:8]
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-published_at"]

class Donation(models.Model):
    TYPE_CHOICES = [("donation", "Donation"), ("csr", "CSR")]
    METHOD_CHOICES = [("bkash", "bKash"), ("nagad", "Nagad"), ("bank", "Bank Transfer")]
    STATUS_CHOICES = [("pending", "Pending verification"), ("verified", "Verified"), ("rejected", "Rejected")]
    receipt_no = models.CharField(max_length=30, unique=True, blank=True)
    contribution_type = models.CharField(max_length=12, choices=TYPE_CHOICES)
    donor_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=40)
    organization_name = models.CharField(max_length=180, blank=True, help_text="For CSR contributions")
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    payment_method = models.CharField(max_length=10, choices=METHOD_CHOICES)
    transaction_id = models.CharField(max_length=120, blank=True)
    payer_account = models.CharField(max_length=60, blank=True)
    payment_note = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    verified_at = models.DateTimeField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.receipt_no:
            self.receipt_no = "APSO-" + uuid.uuid4().hex[:10].upper()
        if self.status == "verified" and not self.verified_at:
            self.verified_at = timezone.now()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.receipt_no} - {self.donor_name}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.subject} - {self.name}"

    class Meta:
        ordering = ["-created_at"]

