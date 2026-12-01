from django.contrib import admin
from django.http import HttpResponse
from django.utils.html import format_html
import qrcode
import io
from .models import Building, Floor, Room, Department

admin.site.register(Department)
admin.site.register(Building)


@admin.register(Floor)
class FloorAdmin(admin.ModelAdmin):
    list_display = ('number', 'department')


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'floor', 'department')
    list_filter = ('department', 'floor__department')
    actions = ['download_qr_codes']

    @admin.action(description='Download QR Codes for Selected Rooms')
    def download_qr_codes(self, request, queryset):
        for room in queryset:
            # The URL the QR code will point to (your localhost for testing)
            url = f"http://127.0.0.1:8000/complaints/submit/?room={room.id}"

            # Generate QR Code
            qr = qrcode.make(url)
            buffer = io.BytesIO()
            qr.save(buffer, format="PNG")

            # Return the image directly as a download
            response = HttpResponse(buffer.getvalue(), content_type="image/png")
            response['Content-Disposition'] = f'attachment; filename="QR_{room.name}.png"'
            return response