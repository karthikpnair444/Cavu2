from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import INTRO_STYLES, Contact, Event, Notice, Offering, Page, SiteSettings, Timing


def page(request, slug):
    current = get_object_or_404(Page, slug=slug, published=True)
    context = {
        "page": current,
        "sections": current.sections.filter(published=True),
        "photos": current.photos.filter(published=True),
    }
    if slug == "home":
        context["notices"] = Notice.objects.filter(published=True).filter(
            Q(show_until__isnull=True) | Q(show_until__gte=timezone.localdate()))
    if slug == "home" or current.kind == "timings":
        context["timings"] = Timing.objects.filter(published=True)
    if current.kind == "offerings":
        context["offerings"] = Offering.objects.filter(published=True)
    if current.kind == "events":
        context["events"] = Event.objects.filter(published=True)
    if current.kind == "contacts":
        context["contacts"] = Contact.objects.filter(published=True)
    context["show_map"] = current.kind == "map" or current.slug == "vazhi"
    if slug == "home":
        settings_row = SiteSettings.objects.first() or SiteSettings()
        context["intro"] = settings_row.intro_style
        preview = request.GET.get("preview")
        if request.user.is_superuser:
            context["intro_choices"] = INTRO_STYLES
            context["intro_saved"] = settings_row.intro_style
            if preview in dict(INTRO_STYLES):
                context["intro"] = preview
                context["previewing"] = True
    return render(request, "website/page.html", context)


@require_POST
def set_intro(request):
    if not request.user.is_superuser:
        raise PermissionDenied
    style = request.POST.get("style")
    if style not in dict(INTRO_STYLES):
        return redirect("home")
    settings_row = SiteSettings.objects.first() or SiteSettings()
    settings_row.intro_style = style
    settings_row.save()
    return redirect(f"/?preview={style}")
