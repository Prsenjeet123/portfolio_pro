from django.db import models

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True

class SiteProfile(TimeStampedModel):
    full_name = models.CharField(max_length=150)
    professional_title = models.CharField(max_length=150)
    short_intro = models.TextField()
    full_bio = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=120, blank=True)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    resume_pdf = models.FileField(upload_to='resume/', blank=True, null=True)
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    hero_cta_primary_text = models.CharField(max_length=50, default='View Projects')
    hero_cta_primary_url = models.CharField(max_length=200, default='/projects/')
    seo_title = models.CharField(max_length=160, blank=True)
    seo_description = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    def __str__(self): return self.full_name

class SkillCategory(TimeStampedModel):
    name = models.CharField(max_length=80)
    sort_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ['sort_order', 'name']
    def __str__(self): return self.name

class Skill(TimeStampedModel):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=80)
    proficiency = models.PositiveSmallIntegerField(default=70)
    highlight = models.BooleanField(default=False)
    class Meta:
        ordering = ['category__sort_order', '-proficiency', 'name']
    def __str__(self): return self.name
