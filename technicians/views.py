from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from complaints.models import Complaint, ComplaintStatusHistory
from .models import TechnicianAssignment, MaintenanceWorkReport
from .forms import WorkStatusForm
# from notifications.services import notify_user


def _get_profile(user):
    return getattr(user, "technician_profile", None)


@login_required
def technician_dashboard(request):
    profile = _get_profile(request.user)
    if not profile:
        return redirect("accounts:login")

    assignments = profile.assignments.select_related("complaint").all()
    stats = {
        "assigned": assignments.filter(complaint__status="ASSIGNED").count(),
        "in_progress": assignments.filter(complaint__status="IN_PROGRESS").count(),
        "resolved": assignments.filter(complaint__status="RESOLVED").count(),
    }
    return render(request, "technicians/technician_dashboard.html",
                  {"assignments": assignments, "stats": stats})


@login_required
def assigned_complaints(request):
    profile = _get_profile(request.user)
    if not profile:
        return redirect("accounts:login")

    assignments = profile.assignments.select_related("complaint").all()
    status_filter = request.GET.get('status', 'ALL')

    if status_filter != 'ALL':
        assignments = assignments.filter(complaint__status=status_filter)

    context = {
        "assignments": assignments,
        "current_filter": status_filter
    }
    return render(request, "technicians/assigned_complaints.html", context)


@login_required
def update_work_status(request, pk):
    assignment = get_object_or_404(TechnicianAssignment, pk=pk, technician__user=request.user)
    complaint = assignment.complaint

    if request.method == "POST":
        form = WorkStatusForm(request.POST, request.FILES)
        if form.is_valid():
            new_status = form.cleaned_data["status"]
            note = form.cleaned_data.get("note", "")

            complaint.status = new_status
            complaint.save()

            ComplaintStatusHistory.objects.create(
                complaint=complaint, status=new_status,
                note=note or "Status updated by technician.",
                changed_by=request.user,
            )

            if new_status == "RESOLVED" and form.cleaned_data.get("work_done"):
                MaintenanceWorkReport.objects.create(
                    assignment=assignment,
                    work_done=form.cleaned_data["work_done"],
                    evidence=form.cleaned_data.get("evidence"),
                )

            # ==========================================
            # IN-APP NOTIFICATION ONLY (NO EMAIL)
            # ==========================================
            if new_status == "RESOLVED":
                notify_user(
                    user=complaint.student,
                    title="Complaint Resolved",
                    message=f"Your complaint {complaint.complaint_id} has been resolved. Please check the app to leave feedback.",
                    email=False  # <-- email disabled
                )
            elif new_status == "IN_PROGRESS":
                notify_user(
                    user=complaint.student,
                    title="Work Started",
                    message=f"A technician has started working on your complaint {complaint.complaint_id}.",
                    email=False  # <-- email disabled
                )
            # ==========================================

            messages.success(request, "Status updated.")
            return redirect("technicians:assigned")
    else:
        form = WorkStatusForm(initial={"status": complaint.status})

    return render(request, "technicians/update_work_status.html",
                  {"form": form, "assignment": assignment})