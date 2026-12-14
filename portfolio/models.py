from django.db import models


class Project(models.Model):
    """A project shown in the Projects section. Add and edit these in the admin panel."""

    title = models.CharField(max_length=150)
    description = models.TextField()
    tech_stack = models.CharField(
        max_length=200, help_text="Comma separated, e.g. Python, Django, MySQL"
    )
    icon = models.CharField(
        max_length=60,
        default="fa-solid fa-code",
        help_text="Font Awesome classes, e.g. fa-solid fa-wallet",
    )
    github_url = models.URLField(blank=True, help_text="Leave empty to hide the GitHub link")
    display_order = models.PositiveIntegerField(default=0, help_text="Smaller numbers appear first")
    is_visible = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(",") if t.strip()]


class ContactMessage(models.Model):
    """A message sent from the website contact form."""

    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=150)
    message = models.TextField(max_length=2000)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} <{self.email}>"
