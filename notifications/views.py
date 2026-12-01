from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Notification


@login_required
def notification_list(request):
    qs = request.user.notifications.all()
    qs.filter(is_read=False).update(is_read=True)
    return render(request, "notifications/notification_list.html",
                  {"notifications": qs})


from django.shortcuts import render

# Create your views here.
