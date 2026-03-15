from django.db import models

class Education(models.Model):
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=120, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ['sort_order', '-start_date']

class Experience(models.Model):
    company = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    location = models.CharField(max_length=120, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)
    summary = models.TextField(blank=True)
    achievements = models.TextField(help_text='One bullet per line')
    sort_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ['sort_order', '-start_date']
    def bullet_points(self):
        return [line.strip() for line in self.achievements.splitlines() if line.strip()]

class Certification(models.Model):
    name = models.CharField(max_length=200)
    issuer = models.CharField(max_length=120)
    issue_date = models.DateField(null=True, blank=True)
    credential_url = models.URLField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ['sort_order', '-issue_date']

class Achievement(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    sort_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ['sort_order', 'title']
