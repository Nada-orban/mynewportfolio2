from django.db import models


class Project(models.Model):
    LEFT, RIGHT = 1, 2
    TECH = ["html", "css", "js", "react", "next", "MUI", "bootstrap", "tailwind", "redux"]

    title = models.CharField(max_length=120)
    body = models.TextField()
    image = models.CharField(max_length=255, help_text="e.g. ../assets/projects/Resto.png")
    github = models.URLField()
    live_url = models.URLField(blank=True)
    tech = models.JSONField(default=list, blank=True, help_text='List, e.g. ["html", "react"]')
    row = models.PositiveIntegerField(help_text="Projects with the same row share a block")
    column = models.PositiveSmallIntegerField(choices=[(LEFT, "Left"), (RIGHT, "Right")])

    class Meta:
        ordering = ["row", "column"]
        constraints = [models.UniqueConstraint(fields=["row", "column"], name="one_per_slot")]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    message = models.TextField(max_length=5000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} <{self.email}>"
