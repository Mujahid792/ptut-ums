from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from complaints.models import Complaint


@login_required
def index(request):
    user = request.user

    # 1. Admin / Authority
    if user.is_superuser or user.role in ["ADMIN", "AUTHORITY"]:
        return redirect("management:dashboard")

    # 2. Student, Teacher, Faculty
    if user.role in ["STUDENT", "TEACHER", "FACULTY"]:
        qs = Complaint.objects.filter(student=user)
        stats = {
            "total": qs.count(),
            "resolved": qs.filter(status="RESOLVED").count(),
            "in_progress": qs.filter(status="IN_PROGRESS").count(),
            "pending": qs.filter(status="PENDING_REVIEW").count(),
        }
        recent = qs.order_by("-created_at")[:5]
        return render(request, "dashboard/student_dashboard.html", {
            "stats": stats,
            "recent": recent
        })

    # 3. Technician
    if user.role == "TECHNICIAN":
        return redirect("technicians:dashboard")

    # 4. Fallback
    return redirect("accounts:login")


# ==========================================
# Landing Page View
# ==========================================
def home_view(request):
    # Always show the landing page, even if logged in
    return render(request, "home.html")