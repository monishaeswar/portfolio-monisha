from django.core.management.base import BaseCommand

from portfolio.models import Project

PROJECTS = [
    ("Personal Expense Tracker", "A web application to record, organise and review daily expenses and spending habits.", "Java, MySQL, HTML/CSS", "fa-solid fa-wallet"),
    ("QR Event Ticketing System", "A ticketing system that generates QR code tickets and verifies them for event entry.", "Java, MySQL, QR Code", "fa-solid fa-qrcode"),
    ("AI Cybersecurity Intrusion Detection System", "A machine learning based system that detects suspicious network activity and possible intrusions.", "Python, Machine Learning", "fa-solid fa-shield-halved"),
    ("Digital Library Portal", "An online portal to browse, search and manage library books and records.", "Java, MySQL, HTML/CSS", "fa-solid fa-book-open"),
    ("House Price Prediction", "A machine learning model that estimates house prices from property features.", "Python, Machine Learning", "fa-solid fa-house"),
    ("Multi-Utility Calculator", "A calculator application that combines several everyday utility tools in one place.", "HTML, CSS, JavaScript", "fa-solid fa-calculator"),
]


class Command(BaseCommand):
    help = "Adds the starter project cards (skips ones that already exist)."

    def handle(self, *args, **options):
        created = 0
        for order, (title, description, tech, icon) in enumerate(PROJECTS, start=1):
            _, was_created = Project.objects.get_or_create(
                title=title,
                defaults={
                    "description": description,
                    "tech_stack": tech,
                    "icon": icon,
                    "display_order": order,
                },
            )
            created += was_created
        self.stdout.write(self.style.SUCCESS(f"Done. {created} project(s) added."))
