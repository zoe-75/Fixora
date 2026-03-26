from django.db import models

# Create your models here.

class Issue(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    error_message = models.TextField(blank=True, null=True)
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