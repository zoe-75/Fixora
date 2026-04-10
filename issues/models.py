from django.db import models

# Create your models here.

class Issue(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    error_message = models.TextField(blank=True, null=True)
    severity = models.CharField(
        max_length=10,
        choices=[
            ('critical', 'Critical'),
            ('high', 'High'),
            ('medium', 'Medium'),
            ('low', 'Low'),
        ],
        default='medium',
    )
    status = models.CharField(
        max_length=10,
        choices=[
            ('open', 'Open'),
            ('resolved', 'Resolved'),
        ],
        default='open',
    )
    assignee = models.CharField(max_length=10, blank=True, default='')
    tags = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Cause(models.Model):
    issue = models.ForeignKey(Issue, related_name="causes", on_delete=models.CASCADE)
    explanation = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cause for {self.issue.title}"



class Fix(models.Model):
    issue = models.ForeignKey(Issue, related_name="fixes", on_delete=models.CASCADE)
    solution = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Fix for {self.issue.title}"