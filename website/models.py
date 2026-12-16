from django.core.validators import RegexValidator
from django.db import models
from django.utils import timezone

colour = RegexValidator(r"^#[0-9a-fA-F]{6}$", "#7a1f12 പോലെ ഒരു കളർ കോഡ് നൽകുക")


location = RegexValidator(r"^-?\d{1,2}(\.\d+)?,\s*-?\d{1,3}(\.\d+)?$", "9.4026852,76.4773359 പോലെ നൽകുക")
MAP_LINK = "https://maps.app.goo.gl/sCDNsjPi7mXkoh6FA"


INTRO_STYLES = [
    ("door", "നട തുറക്കൽ (Temple doors)"),
    ("lamp", "ദീപം തെളിയൽ (Lighting lamps)"),
    ("flower", "പുഷ്പവൃഷ്ടി (Flower shower)"),
    ("none", "ആനിമേഷൻ വേണ്ട (None)"),
]


def text(label, default="", length=200):
    return models.CharField(label, max_length=length, default=default, blank=True)


class SiteSettings(models.Model):
    """One row holding everything that appears on every page."""

    name = text("ക്ഷേത്രത്തിന്റെ പേര്", "ശ്രീ സർപ്പയക്ഷി ക്ഷേത്രം")
    subname = text("പേരിന് മുകളിലെ വരി", "ചാത്തനാട്ടുകാവ്")
    place = text("സ്ഥലം", "മിത്രക്കരി")
    hero_text = models.TextField("മുഖചിത്രത്തിനൊപ്പമുള്ള വാചകം", blank=True)
    hero_image = models.ImageField("മുഖചിത്രം", upload_to="site/", blank=True)
    logo = models.ImageField("ലോഗോ", upload_to="site/", blank=True)
    address = models.TextField("വിലാസം", blank=True)
    map_url = models.URLField("Google Maps ലിങ്ക്", default=MAP_LINK, blank=True)
    map_location = models.CharField("മാപ്പിലെ സ്ഥാനം (latitude,longitude)", max_length=50,
                                    default="9.4026852,76.4773359", blank=True, validators=[location])
    directions_label = text("ബട്ടൺ: വഴി കാണിക്കുക", "വഴി കാണിക്കുക (Directions)")
    footer_text = text("താഴത്തെ വരി", "സർപ്പയക്ഷിയമ്മ ശരണം", 300)

    bank_name = text("ബാങ്ക്, ശാഖ")
    bank_account = text("അക്കൗണ്ട് നമ്പർ")
    bank_ifsc = text("IFSC")
    show_bank = models.BooleanField("ബാങ്ക് വിവരം സൈറ്റിൽ കാണിക്കുക", default=False)

    primary_colour = models.CharField("പ്രധാന നിറം", max_length=7, default="#6e1b10", validators=[colour])
    accent_colour = models.CharField("അലങ്കാര നിറം", max_length=7, default="#e3a21a", validators=[colour])
    background_colour = models.CharField("പശ്ചാത്തല നിറം", max_length=7, default="#fdf8ee", validators=[colour])
    custom_css = models.TextField("അധിക CSS (അറിയുമെങ്കിൽ മാത്രം)", blank=True)

    notice_label = text("തലക്കെട്ട്: അറിയിപ്പ്", "അറിയിപ്പ്")
    timing_label = text("തലക്കെട്ട്: നട സമയം", "നട തുറക്കുന്ന സമയം")
    offering_label = text("തലക്കെട്ട്: വഴിപാട്", "വഴിപാട്")
    detail_label = text("തലക്കെട്ട്: വിവരം", "വിവരം")
    price_label = text("തലക്കെട്ട്: നിരക്ക്", "നിരക്ക്")
    date_pending_label = text("തീയതി ഇല്ലാത്തപ്പോൾ", "തീയതി പിന്നീട് അറിയിക്കും")
    bank_label = text("തലക്കെട്ട്: ബാങ്ക്", "വഴിപാടിനും സംഭാവനയ്ക്കും ബാങ്ക് വിവരം")
    map_label = text("ബട്ടൺ: മാപ്പ്", "മാപ്പിൽ കാണുക")

    login_label = text("ലിങ്ക്: സ്റ്റാഫ് ലോഗിൻ", "സ്റ്റാഫ് ലോഗിൻ")
    admin_label = text("ലിങ്ക്: അഡ്മിൻ പാനൽ", "അഡ്മിൻ പാനൽ")
    edit_page_label = text("ബട്ടൺ: പേജ് തിരുത്തുക", "ഈ പേജ് തിരുത്തുക")
    edit_site_label = text("ബട്ടൺ: പൊതു വിവരം തിരുത്തുക", "പൊതു വിവരങ്ങൾ")
    account_label = text("അക്കൗണ്ട് നമ്പറിന്റെ തലക്കെട്ട്", "A/C")
    ifsc_label = text("IFSC തലക്കെട്ട്", "IFSC")
    currency_symbol = text("രൂപ ചിഹ്നം", "₹", 10)

    credit_label = text("ക്രെഡിറ്റ്: ആദ്യ വരി", "Developed and maintained by :")
    credit_name = text("ക്രെഡിറ്റ്: സ്ഥാപനത്തിന്റെ പേര്", "AbaKus Technologies")
    credit_url = models.URLField("ക്രെഡിറ്റ് ബട്ടണിന്റെ ലിങ്ക് (hyperlink)", blank=True)

    intro_style = models.CharField("തുടക്കത്തിലെ ആനിമേഷൻ", max_length=10, choices=INTRO_STYLES, default="door")
    intro_text = text("ആനിമേഷനിലെ വാചകം", "സർപ്പയക്ഷിയമ്മ ശരണം")
    skip_label = text("ബട്ടൺ: ആനിമേഷൻ ഒഴിവാക്കുക", "Skip")

    class Meta:
        verbose_name = verbose_name_plural = "1. പൊതു വിവരങ്ങളും ഡിസൈനും"

    def __str__(self):
        return "പൊതു വിവരങ്ങൾ"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)


class Ordered(models.Model):
    order = models.PositiveIntegerField("ക്രമം", default=10)
    published = models.BooleanField("സൈറ്റിൽ കാണിക്കുക", default=True)

    class Meta:
        abstract = True
        ordering = ["order", "id"]


class Page(Ordered):
    KINDS = [
        ("text", "സാധാരണ പേജ്"),
        ("offerings", "വഴിപാട് പട്ടിക ഉള്ളത്"),
        ("timings", "സമയവിവര പട്ടിക ഉള്ളത്"),
        ("events", "വിശേഷ ദിവസങ്ങൾ ഉള്ളത്"),
        ("contacts", "ബന്ധപ്പെടാനുള്ളവരുടെ പട്ടിക ഉള്ളത്"),
        ("map", "വഴിയും Google Map-ഉം ഉള്ളത്"),
    ]
    title = models.CharField("തലക്കെട്ട്", max_length=200)
    menu_title = models.CharField("മെനുവിലെ പേര്", max_length=60)
    slug = models.SlugField("വിലാസം (ഇംഗ്ലീഷിൽ)", unique=True, help_text="'home' എന്നത് ആദ്യ പേജാണ്")
    kind = models.CharField("പേജ് തരം", max_length=20, choices=KINDS, default="text")
    intro = models.TextField("ആമുഖം", blank=True)

    class Meta(Ordered.Meta):
        verbose_name = "പേജ്"
        verbose_name_plural = "2. പേജുകളും ഉള്ളടക്കവും"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse("home") if self.slug == "home" else reverse("page", args=[self.slug])


class Section(Ordered):
    page = models.ForeignKey(Page, models.CASCADE, related_name="sections", verbose_name="പേജ്")
    heading = models.CharField("ഉപതലക്കെട്ട്", max_length=200, blank=True)
    body = models.TextField("വിവരണം", blank=True, help_text="ഖണ്ഡികകൾക്കിടയിൽ ഒരു വരി ഒഴിച്ചിടുക")
    image = models.ImageField("ചിത്രം", upload_to="sections/", blank=True)

    class Meta(Ordered.Meta):
        verbose_name = "ഭാഗം"
        verbose_name_plural = "ഭാഗങ്ങൾ"

    def __str__(self):
        return self.heading or f"ഭാഗം {self.order}"


class Photo(Ordered):
    page = models.ForeignKey(Page, models.CASCADE, related_name="photos", verbose_name="പേജ്")
    image = models.ImageField("ചിത്രം", upload_to="photos/")
    caption = models.CharField("അടിക്കുറിപ്പ്", max_length=200, blank=True)

    class Meta(Ordered.Meta):
        verbose_name = "ഫോട്ടോ"
        verbose_name_plural = "ഫോട്ടോകൾ"

    def __str__(self):
        return self.caption or self.image.name


class Timing(Ordered):
    label = models.CharField("വിവരണം", max_length=150)
    time = models.CharField("സമയം", max_length=60)

    class Meta(Ordered.Meta):
        verbose_name = "സമയം"
        verbose_name_plural = "3. നട സമയം"

    def __str__(self):
        return f"{self.label} {self.time}"


class Offering(Ordered):
    deity = models.CharField("ദേവത", max_length=100)
    name = models.CharField("വഴിപാട്", max_length=200)
    details = models.TextField("വിവരം / ഫലം", blank=True)
    price = models.CharField("നിരക്ക് (₹)", max_length=30, blank=True)

    class Meta(Ordered.Meta):
        verbose_name = "വഴിപാട്"
        verbose_name_plural = "4. വഴിപാടുകളും നിരക്കും"

    def __str__(self):
        return f"{self.deity}: {self.name}"


class Event(Ordered):
    title = models.CharField("വിശേഷം", max_length=200)
    start_date = models.DateField("തീയതി (തുടക്കം)", null=True, blank=True)
    end_date = models.DateField("തീയതി (അവസാനം)", null=True, blank=True)
    details = models.TextField("വിവരം", blank=True)

    class Meta(Ordered.Meta):
        verbose_name = "വിശേഷ ദിവസം"
        verbose_name_plural = "5. വിശേഷ ദിവസങ്ങളും തീയതികളും"

    def __str__(self):
        return self.title

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.end_date and not self.start_date:
            raise ValidationError({"start_date": "തുടക്ക തീയതി നൽകുക"})
        if self.end_date and self.end_date < self.start_date:
            raise ValidationError({"end_date": "അവസാന തീയതി തുടക്കത്തിന് മുമ്പാകരുത്"})

    @property
    def date_text(self):
        """Empty once the date has passed, so old dates never stay on the site."""
        last = self.end_date or self.start_date
        if not self.start_date or last < timezone.localdate():
            return ""
        shown = self.start_date.strftime("%d-%m-%Y")
        if self.end_date and self.end_date != self.start_date:
            shown += " – " + self.end_date.strftime("%d-%m-%Y")
        return shown


class Notice(Ordered):
    message = models.TextField("അറിയിപ്പ്")
    show_until = models.DateField("ഈ തീയതി വരെ കാണിക്കുക", null=True, blank=True)

    class Meta(Ordered.Meta):
        verbose_name = "അറിയിപ്പ്"
        verbose_name_plural = "6. അറിയിപ്പുകൾ"

    def __str__(self):
        return self.message[:60]


class Contact(Ordered):
    role = models.CharField("സ്ഥാനം", max_length=150)
    name = models.CharField("പേര്", max_length=150)
    phones = models.CharField("ഫോൺ (കോമ ഇട്ട്)", max_length=150, blank=True)

    class Meta(Ordered.Meta):
        verbose_name = "വ്യക്തി"
        verbose_name_plural = "7. ഭാരവാഹികളും ഫോൺ നമ്പറും"

    def __str__(self):
        return f"{self.role}: {self.name}"

    @property
    def phone_list(self):
        return [p.strip() for p in self.phones.split(",") if p.strip()]
