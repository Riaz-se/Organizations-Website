from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse
from django.views.decorators.http import require_http_methods
from django.db.models import Sum
from .models import SiteSettings, Activity, Project, GalleryItem, CommitteeMember, NewsPost, Donation, HeroSlide
from .forms import DonationForm, ContactForm
from django.utils.text import slugify
from django.http import Http404

def home(request):
    context = {
        "activities": Activity.objects.filter(
            is_published=True
        )[:3],

        "projects": Project.objects.filter(
            is_published=True
        )[:3],

        "hero_slides": HeroSlide.objects.filter(
            is_published=True
        ).order_by("display_order", "id"),
    }

    return render(
        request,
        "organization/home.html",
        context
    )

def about(request):
    return render(request, "organization/about.html")

def activities(request):
    return render(request, "organization/activities.html", {"activities": Activity.objects.filter(is_published=True)})
def activity_detail(request, slug):
    activity = get_object_or_404(
        Activity,
        slug=slug,
        is_published=True
    )

    return render(
        request,
        "organization/activity_detail.html",
        {"activity": activity}
    )

def projects(request):
    return render(request, "organization/projects.html", {"projects": Project.objects.filter(is_published=True)})

def project_detail(request, slug):
    project = get_object_or_404(
        Project,
        slug=slug,
        is_published=True
    )

    return render(
        request,
        "organization/project_detail.html",
        {"project": project}
    )

def gallery(request):
    gallery_items = GalleryItem.objects.filter(
        is_published=True,
        media_type="photo",
        image__isnull=False
    ).exclude(album="").order_by("id")

    albums = {}

    for item in gallery_items:
        album_slug = slugify(item.album)

        if not album_slug:
            continue

        if album_slug not in albums:
            albums[album_slug] = {
                "name": item.album,
                "slug": album_slug,
                "cover": item,
                "count": 0,
                "album_date": item.date,
            }

        albums[album_slug]["count"] += 1

    sorted_albums = sorted(
        albums.values(),
        key=lambda album: (
            album["album_date"] is not None,
            album["album_date"]
        ),
        reverse=True
    )

    return render(
        request,
        "organization/gallery.html",
        {
            "albums": sorted_albums
        }
    )


def gallery_album_detail(request, album_slug):
    gallery_items = GalleryItem.objects.filter(
        is_published=True,
        media_type="photo",
        image__isnull=False
    ).exclude(album="")

    album_name = None

    for name in gallery_items.values_list(
        "album", flat=True
    ).distinct():

        if slugify(name) == album_slug:
            album_name = name
            break

    if album_name is None:
        raise Http404("Album not found")

    items = gallery_items.filter(
        album=album_name
    ).order_by("-date", "-id")

    return render(
        request,
        "organization/gallery_album_detail.html",
        {
            "album_name": album_name,
            "items": items,
            "album_date": items.first().date if items.exists() else None,
        }
    )


def committee(request):
    return render(request, "organization/committee.html", {
        "advisors": CommitteeMember.objects.filter(
            is_published=True,
            group="advisor"
        ).order_by("id"),

        "executive_members": CommitteeMember.objects.filter(
            is_published=True,
            group="executive"
        ).order_by("id"),

        "committee_members": CommitteeMember.objects.filter(
            is_published=True,
            group="committee"
        ).order_by("id"),
    })

def news(request):
    return render(request, "organization/news.html", {"posts": NewsPost.objects.filter(is_published=True)})

def news_detail(request, slug):
    post = get_object_or_404(NewsPost, slug=slug, is_published=True)
    return render(request, "organization/news_detail.html", {"post": post})

def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Thank you. Your message has been submitted.")
        return redirect("contact")
    return render(request, "organization/contact.html", {"form": form})

def donate(request):
    form = DonationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        contribution = form.save()
        messages.success(request, "Your contribution details have been submitted. It will remain pending until the organization verifies the payment.")
        return redirect("donation_status", receipt_no=contribution.receipt_no)
    return render(request, "organization/donate.html", {"form": form})

def donation_status(request, receipt_no):
    contribution = get_object_or_404(Donation, receipt_no=receipt_no)
    return render(request, "organization/donation_status.html", {"contribution": contribution})

def receipt_pdf(request, receipt_no):
    contribution = get_object_or_404(Donation, receipt_no=receipt_no, status="verified")
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        from reportlab.lib.units import mm
        import io
        buffer = io.BytesIO()
        pdf = canvas.Canvas(buffer, pagesize=A4)
        width, height = A4
        y = height - 35 * mm
        pdf.setTitle(f"Receipt {contribution.receipt_no}")
        pdf.setFont("Helvetica-Bold", 19)
        pdf.drawString(25 * mm, y, "ALOKITO POMBAISH SOCIAL ORGANIZATION")
        y -= 14 * mm
        pdf.setFont("Helvetica-Bold", 15)
        pdf.drawString(25 * mm, y, "OFFICIAL CONTRIBUTION RECEIPT")
        y -= 18 * mm
        pdf.setFont("Helvetica", 11)
        lines = [
            f"Receipt Number: {contribution.receipt_no}",
            f"Date: {contribution.verified_at.strftime('%d %B %Y') if contribution.verified_at else contribution.created_at.strftime('%d %B %Y')}",
            f"Contributor: {contribution.donor_name}",
            f"Contribution Type: {contribution.get_contribution_type_display()}",
            f"Organization: {contribution.organization_name or 'N/A'}",
            f"Amount: BDT {contribution.amount:,.2f}",
            f"Payment Method: {contribution.get_payment_method_display()}",
            f"Transaction / Reference: {contribution.transaction_id or 'N/A'}",
            "Status: VERIFIED",
        ]
        for line in lines:
            pdf.drawString(25 * mm, y, line[:110])
            y -= 10 * mm
        y -= 10 * mm
        pdf.setFont("Helvetica-Oblique", 10)
        pdf.drawString(25 * mm, y, "Thank you for supporting our community initiatives.")
        pdf.showPage()
        pdf.save()
        response = HttpResponse(buffer.getvalue(), content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="{contribution.receipt_no}.pdf"'
        return response
    except ImportError:
        return HttpResponse("PDF library is not installed. Run: pip install reportlab", status=500)
