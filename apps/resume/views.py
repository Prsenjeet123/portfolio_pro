from django.views.generic import TemplateView
from .models import Education, Experience, Certification, Achievement
class ResumePageView(TemplateView):
    template_name = 'resume/resume_page.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['educations'] = Education.objects.all()
        context['experiences'] = Experience.objects.all()
        context['certifications'] = Certification.objects.all()
        context['achievements'] = Achievement.objects.all()
        return context
