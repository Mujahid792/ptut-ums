from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Notification

@login_required
def notification_list(request):
    # Only fetch notifications, do NOT automatically mark them as read
    notifications = request.user.notifications.all().order_by('-created_at')
    return render(request, "notifications/notification_list.html",
                  {"notifications": notifications})

@login_required
def mark_as_read(request, pk):
    # Find the specific notification
    notification = get_object_or_404(Notification, pk=pk, user=request.user)
    notification.is_read = True
    notification.save()
    return redirect("notifications:list")

@login_required
def mark_all_read(request):
    # Mark all unread notifications as read
    request.user.notifications.filter(is_read=False).update(is_read=True)
    return redirect("notifications:list")