import django
import os

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from courses.models import Course
from enrollments.models import Enrollment
from django.db import connection

# Reset queries
connection.queries = []

# N+1 Problem
print("=== N+1 Problem ===")
courses = Course.objects.all()
for c in courses:
    print(c.instructor.username)
print("Queries (N+1):", len(connection.queries))

# Optimized queries
connection.queries = []
print("\n=== Optimized ===")
courses = Course.objects.for_listing()
for c in courses:
    print(c.instructor.username, c.total_lessons)
print("Queries (Optimized):", len(connection.queries))