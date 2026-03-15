# Architecture

## Apps
- portfolio: global profile, hero, homepage, skills
- projects: project listing and detail pages
- resume: education, experience, certifications, achievements
- contact: contact form, stored messages, email task
- blog: optional updates section
- accounts: future editor/user expansion

## Runtime flow
Browser -> Nginx -> Gunicorn -> Django -> PostgreSQL / Redis

## Cost-aware deployment
Single EC2 instance running Django, PostgreSQL, and Redis is the safest beginner setup.
