from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import ComplaintForm, FeedbackForm
from .models import Complaint, ComplaintImage, ComplaintStatusHistory, ComplaintFeedback
from .utils import generate_complaint_id
from locations.models import Department, Room


# --- 1. SUBMIT COMPLAINT ---
@login_required
def submit_complaint(request):
    room_id = request.GET.get('room')
    initial_data = {}

    if room_id:
        try:
            room = Room.objects.get(id=room_id)
            initial_data['location'] = room.id
        except Room.DoesNotExist:
            pass

    if request.method == "POST":
        form = ComplaintForm(request.POST)
        images = request.FILES.getlist("images")
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.student = request.user
            complaint.complaint_id = generate_complaint_id()
            complaint.save()

            for img in images:
                ComplaintImage.objects.create(complaint=complaint, image=img)

            ComplaintStatusHistory.objects.create(
                complaint=complaint, status="PENDING_REVIEW",
                note="Complaint submitted.", changed_by=request.user,
            )
            messages.success(request, f"Complaint {complaint.complaint_id} submitted.")
            return redirect("complaints:detail", pk=complaint.pk)
    else:
        form = ComplaintForm(initial=initial_data)

    # Fetch departments and rooms for the cascading dropdown
    departments = Department.objects.all()
    rooms = Room.objects.select_related('floor', 'department').all()

    return render(request, "complaints/submit_complaint.html", {
        "form": form,
        "departments": departments,
        "rooms": rooms,
    })


# --- 2. COMPLAINT LIST ---
@login_required
def complaint_list(request):
    qs = Complaint.objects.select_related("category", "student")
    if request.user.role in ["STUDENT", "TEACHER", "FACULTY"]:
        qs = qs.filter(student=request.user)

    status_filter = request.GET.get('status', 'ALL')
    if status_filter != 'ALL':
        qs = qs.filter(status=status_filter)

    return render(request, "complaints/complaint_list.html", {
        "complaints": qs,
        "current_filter": status_filter
    })


# --- 3. COMPLAINT DETAIL ---
@login_required
def complaint_detail(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    return render(request, "complaints/complaint_detail.html", {"complaint": complaint})


# --- 4. TRACK COMPLAINT ---
def track_complaint(request):
    complaint = None
    cid = request.GET.get("complaint_id")
    if cid:
        complaint = Complaint.objects.filter(complaint_id__iexact=cid).first()
    history = complaint.history.all() if complaint else []
    return render(request, "complaints/track_complaint.html",
                  {"complaint": complaint, "history": history, "cid": cid or ""})


# --- 5. FEEDBACK ---
@login_required
def give_feedback(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk, student=request.user)
    if hasattr(complaint, "feedback"):
        return redirect("complaints:detail", pk=pk)
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            fb = form.save(commit=False)
            fb.complaint = complaint
            fb.save()
            messages.success(request, "Thank you for your feedback!")
            return redirect("complaints:detail", pk=pk)
    else:
        form = FeedbackForm()
    return render(request, "complaints/feedback_form.html", {"form": form, "complaint": complaint})