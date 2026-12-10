from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .decorators import jwt_login_required
from .forms import FaultReportForm, PriorityForm
from .models import FaultReport
from .services import login_to_accounts

ADMINS = ("ADMIN_1", "ADMIN_2")


def web_login(request):
    if request.method == "POST":
        try:
            tokens = login_to_accounts(request.POST["username"], request.POST["password"])
        except ConnectionError:
            messages.error(request, "Le service des comptes ne répond pas. Vérifiez que PC 1 est lancé.")
            return render(request, "reports/login.html")
        if tokens:
            request.session["access"] = tokens["access"]
            return redirect("report_list")
        messages.error(request, "Nom d’utilisateur ou mot de passe incorrect.")
    return render(request, "reports/login.html")


def web_logout(request):
    request.session.flush()
    return redirect("web_login")


@jwt_login_required
def report_list(request):
    user = request.jwt_user
    reports = FaultReport.objects.all().order_by("-created_at")
    if user["role"] == "STUDENT":
        reports = reports.filter(student_id=user["user_id"])
    elif user["role"] not in ADMINS:
        messages.error(request, "Votre rôle ne permet pas de voir les signalements.")
        reports = FaultReport.objects.none()
    return render(request, "reports/report_list.html", {"reports": reports})


@jwt_login_required
def report_create(request):
    if request.jwt_user["role"] != "STUDENT":
        messages.error(request, "Seuls les étudiants peuvent créer un signalement.")
        return redirect("report_list")
    form = FaultReportForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        report = form.save(commit=False)
        report.student_id = request.jwt_user["user_id"]
        report.save()
        messages.success(request, "Signalement envoyé.")
        return redirect("report_detail", pk=report.pk)
    return render(request, "reports/report_create.html", {"form": form})


@jwt_login_required
def report_detail(request, pk):
    user = request.jwt_user
    report = get_object_or_404(FaultReport, pk=pk)
    if user["role"] == "STUDENT" and report.student_id != int(user["user_id"]):
        messages.error(request, "Vous ne pouvez pas voir ce signalement.")
        return redirect("report_list")

    priority_form = None
    if user["role"] == "ADMIN_2":
        priority_form = PriorityForm(request.POST or None, instance=report)
        if request.method == "POST" and priority_form.is_valid():
            priority_form.save()
            messages.success(request, "Priorité mise à jour.")
            return redirect("report_detail", pk=pk)

    return render(request, "reports/report_detail.html",
                  {"report": report, "priority_form": priority_form})
