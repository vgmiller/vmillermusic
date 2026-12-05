from django import forms
from django.contrib import admin
from django.forms import ModelChoiceField
from django.utils.safestring import mark_safe

from music.models import Composer, Concert, Ensemble, Movement, Piece, Program, ProgramSlot, Venue

TIME_QUICK_OPTIONS = ["02:00 PM", "05:00 PM", "06:00 PM", "07:00 PM", "07:30 PM", "08:00 PM"]


class TimeInputWithDatalist(forms.TimeInput):
    def render(self, name, value, attrs=None, renderer=None):
        attrs = {**(attrs or {}), "list": f"{name}-quick-times"}
        options = "".join(f'<option value="{option}">' for option in TIME_QUICK_OPTIONS)
        datalist = f'<datalist id="{attrs["list"]}">{options}</datalist>'
        return mark_safe(str(super().render(name, value, attrs, renderer)) + datalist)


class ConcertAdminForm(forms.ModelForm):
    time = forms.TimeField(
        widget=TimeInputWithDatalist(format="%I:%M %p"),
        input_formats=["%I:%M %p", "%H:%M:%S", "%H:%M"],
    )

    class Meta:
        model = Concert
        fields = "__all__"


class PieceAdmin(admin.ModelAdmin):
    list_display = (
        "get_composerName",
        "name",
    )

    def get_composerName(self, obj):
        return obj.composer.lastName

    get_composerName.short_description = "Composer"

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "composer":
            return ComposerChoiceField(queryset=Composer.objects.order_by("lastName"))
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


admin.site.register(Piece, PieceAdmin)


class PieceChoiceField(ModelChoiceField):
    def label_from_instance(self, piece_instance):
        return "%s %s" % (piece_instance.composer.lastName, piece_instance.name)


class MovementAdmin(admin.ModelAdmin):
    list_display = ("get_pieceName", "name", "order")

    def get_pieceName(self, obj):
        return obj.piece.name

    get_pieceName.short_description = "Piece"

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "piece":
            return PieceChoiceField(queryset=Piece.objects.order_by("composer__lastName"))
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


admin.site.register(Movement, MovementAdmin)


class ComposerAdmin(admin.ModelAdmin):
    list_display = (
        "lastName",
        "firstName",
    )


admin.site.register(Composer, ComposerAdmin)


class ComposerChoiceField(ModelChoiceField):
    def label_from_instance(self, composer_instance):
        return composer_instance.lastName


class ProgramAdmin(admin.ModelAdmin):
    list_display = ("name", "description")


admin.site.register(Program, ProgramAdmin)


class ProgramChoiceField(ModelChoiceField):
    def label_from_instance(self, program_instance):
        return program_instance.name


class ProgramSlotAdmin(admin.ModelAdmin):
    list_display = ("get_programName", "get_pieceName", "order")

    def get_pieceName(self, obj):
        return obj.piece.name

    get_pieceName.short_description = "Piece"

    def get_programName(self, obj):
        return obj.program.name

    get_programName.short_description = "Program"

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "piece":
            return PieceChoiceField(queryset=Piece.objects.order_by("composer__lastName"))
        if db_field.name == "program":
            return ProgramChoiceField(queryset=Program.objects.all())
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


admin.site.register(ProgramSlot, ProgramSlotAdmin)


class ConcertAdmin(admin.ModelAdmin):
    form = ConcertAdminForm
    list_display = (
        "date",
        "get_ensembleName",
        "programNote",
    )
    ordering = ["-date"]

    def get_ensembleName(self, obj):
        return obj.ensemble.name

    get_ensembleName.short_description = "Ensemble"

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "ensemble":
            return EnsembleChoiceField(queryset=Ensemble.objects.order_by("name"))
        if db_field.name == "venue":
            return VenueChoiceField(queryset=Venue.objects.order_by("name"))
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


admin.site.register(Concert, ConcertAdmin)


class EnsembleChoiceField(ModelChoiceField):
    def label_from_instance(self, ensemble_instance):
        return ensemble_instance.name


class VenueChoiceField(ModelChoiceField):
    def label_from_instance(self, venue_instance):
        return venue_instance.name


class EnsembleAdmin(admin.ModelAdmin):
    list_display = ("name",)


admin.site.register(Ensemble, EnsembleAdmin)


class VenueAdmin(admin.ModelAdmin):
    list_display = ("name",)


admin.site.register(Venue, VenueAdmin)
