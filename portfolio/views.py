import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from .forms import ContactForm
from .models import Project


def home(request):

    projects = [
        {
            "title": "Personal Expense Tracker",
            "description": "A web application to manage and track personal expenses.",
            "icon": "fa-solid fa-wallet",
            "tech_list": ["Python", "Django", "MySQL"],
            "github_url": "YOUR_GITHUB_LINK",
        },
        {
            "title": "Digital Library Portal",
            "description": "A library management system for students and librarians.",
            "icon": "fa-solid fa-book",
            "tech_list": ["Python", "Django", "MySQL", "Bootstrap"],
            "github_url": "YOUR_GITHUB_LINK",
        },
        {
            "title": "AI Cybersecurity IDS",
            "description": "An intrusion detection system to identify suspicious network activities.",
            "icon": "fa-solid fa-shield-halved",
            "tech_list": ["Java", "Spring Boot", "Machine Learning"],
            "github_url": "YOUR_GITHUB_LINK",
        },
    ]

    return render(request, "index.html", {"projects": projects})

@require_POST
def contact_api(request):
    """Saves a contact-form message. Expects JSON: name, email, message."""
    try:
        data = json.loads(request.body or "{}")
    except json.JSONDecodeError:
        return JsonResponse({"message": "Invalid request."}, status=400)

    form = ContactForm(data)
    if not form.is_valid():
        first_error = next(iter(form.errors.values()))[0]
        return JsonResponse({"message": first_error}, status=400)

    form.save()
    return JsonResponse(
        {"message": "Thank you! Your message has been received."}, status=201
    )
