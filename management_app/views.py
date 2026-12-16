from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
import csv
from django.http import HttpResponse

from accounts.decorators import role_required
from complaints.models import Complaint, ComplaintStatusHistory, ComplaintCategory
from complaints.forms import ComplaintCategoryForm
from technicians.models import TechnicianProfile, TechnicianAssignment
from .models import ReviewLog
from notifications.services import notify_user

@login_required
@role_required("AUTHORITY", "ADMIN")
def authority_dashboard(request):
    qs = Complaint.objects.all()
    stats = {
        "total": qs.count(),
        "pending": qs.filter(status="PENDING_REVIEW").count(),
        "assigned": qs.filter(status="ASSIGNED").count(),
        "resolved": qs.filter(status="RESOLVED").count(),
    }
    recent = qs.order_by("-created_at")[:5]
    return render(request, "management_app/authority_dashboard.html",
                  {"stats": stats, "recent": recent})

@login_required
@role_required("AUTHORITY", "ADMIN")
def all_complaints(request):
    complaints = Complaint.objects.all().order_by("-created_at")
    status_filter = request.GET.get('status', 'ALL')
    if status_filter != 'ALL':
        complaints = complaints.filter(status=status_filter)

    return render(request, "management_app/all_complaints.html", {
        "complaints": complaints,
        "current_filter": status_filter
    })

@login_required
@role_required("AUTHORITY", "ADMIN")
def review_complaint(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    if request.method == "POST":
        decision = request.POST.get("decision")
        remarks = request.POST.get("remarks", "")
        ReviewLog.objects.create(complaint=complaint, reviewer=request.user,
                                 decision=decision, remarks=remarks)
        if decision == "APPROVED":
            complaint.status = "ASSIGNED"
        elif decision == "REJECTED":
            complaint.status = "REJECTED"
        complaint.save()
        ComplaintStatusHistory.objects.create(
            complaint=complaint, status=complaint.status,
            note=f"Reviewed: {decision}. {remarks}", changed_by=request.user)
        messages.success(request, "Review saved.")
        return redirect("management:assign", pk=pk)
    return render(request, "management_app/review_complaint.html", {"complaint": complaint})

from notifications.services import notify_user

@login_required
@role_required("AUTHORITY", "ADMIN")
def assign_technician(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    technicians = TechnicianProfile.objects.select_related("user").filter(available=True)

    if request.method == "POST":
        tech_id = request.POST.get("technician")
        note = request.POST.get("note", "")
        tech = get_object_or_404(TechnicianProfile, pk=tech_id)

        TechnicianAssignment.objects.update_or_create(
            complaint=complaint,
            defaults={"technician": tech, "note": note},
        )

        complaint.status = "ASSIGNED"
        complaint.save()

        # Send email IMMEDIATELY after saving status
        try:
            notify_user(
                user=complaint.student,
                title="Technician Assigned",
                message=f"Good news! A technician ({tech.user.get_full_name() or tech.user.username}) has been assigned to your complaint {complaint.complaint_id}.",
                email=True,
            )
        except Exception as e:
            print(f"Email failed: {e}")

        ComplaintStatusHistory.objects.create(
            complaint=complaint,
            status="ASSIGNED",
            note=f"Assigned to {tech.user.get_full_name() or tech.user.username}.",
            changed_by=request.user,
        )

        messages.success(request, "Technician assigned successfully.")
        return redirect("management:dashboard")

    return render(
        request,
        "management_app/assign_technician.html",
        {"complaint": complaint, "technicians": technicians},
    )

@login_required
@role_required("AUTHORITY", "ADMIN")
def reports_view(request):
    by_cat = (Complaint.objects.values("category__name")
              .annotate(total=Count("id")).order_by("-total"))
    return render(request, "management_app/reports.html", {"by_cat": by_cat})

@login_required
@role_required("AUTHORITY", "ADMIN")
def manage_categories(request):
    categories = ComplaintCategory.objects.all()
    if request.method == "POST":
        form = ComplaintCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Category added successfully.")
            return redirect("management:categories")
    else:
        form = ComplaintCategoryForm()

    return render(request, "management_app/manage_categories.html", {
        "categories": categories,
        "form": form
    })

@login_required
@role_required("AUTHORITY", "ADMIN")
def export_complaints_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="complaints_report.csv"'

    writer = csv.writer(response)
    writer.writerow(['Complaint ID', 'Student Name', 'Category', 'Location', 'Priority', 'Status', 'Date Submitted'])

    complaints = Complaint.objects.all().order_by('-created_at')

    for c in complaints:
        writer.writerow([
            c.complaint_id,
            c.student.get_full_name() or c.student.username,
            c.category.name,
            str(c.location) if c.location else "N/A",
            c.get_priority_display(),
            c.get_status_display(),
            c.created_at.strftime("%Y-%m-%d %H:%M"),
        ])

    return response