"""
sets up and starts the Django development server for testing

The server will start on http://127.0.0.1:8000/

Available endpoints:
- GET  /                     - API info and available endpoints
- GET  /health/              - Health check
- GET  /passes/              - List all parking passes
- POST /passes/create/       - Create a new parking pass
- GET  /passes/<uuid>/       - Get parking pass info (includes validation)
- DELETE /passes/<uuid>/delete/ - Delete a specific parking pass
- DELETE /passes/all/        - Delete ALL parking passes
"""

import os
import sys
import django
from django.core.management import execute_from_command_line


def setup_django():
    """Initialize Django settings and setup"""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_settings")
    django.setup()


def check_database():
    """Check if database exists and is properly set up"""
    from parking.models import ParkingPass

    try:
        # Test database connection
        ParkingPass.objects.count()
        print("✓ Database connection successful")
        return True
    except Exception as e:
        print(f"✗ Database error: {e}")
        return False


def create_sample_data():
    """Create sample parking passes if none exist"""
    from parking.models import ParkingPass

    if (pass_count := ParkingPass.objects.count()) == 0:
        print("Creating sample parking passes...")

        # Create passes and print their UUIDs directly
        print(f"✓ Created valid pass: {ParkingPass.objects.create(is_valid=True).uuid}")
        print(f"✓ Created invalid pass: {ParkingPass.objects.create(is_valid=False).uuid}")

        print(f"Sample data created. Total passes: {ParkingPass.objects.count()}")
    else:
        print(f"✓ Database has {pass_count} existing parking passes")


def print_api_info():
    """Print API endpoint information"""
    print(f"""
{"=" * 60}
🚗 PARKING VALIDATION API SERVER
{"=" * 60}
Server starting at: http://127.0.0.1:8000/

Available endpoints (RESTful):
• GET  /                        - API info and available endpoints
• GET  /health/                 - Health check
• GET  /passes/                 - List all parking passes
• POST /passes/create/          - Create a new parking pass
• GET  /passes/<uuid>/          - Get parking pass info (includes validation)
• DELETE /passes/<uuid>/delete/ - Delete a specific parking pass
• DELETE /passes/all/           - Delete ALL parking passes

Example curl commands:
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/health/
curl http://127.0.0.1:8000/passes/
curl -X POST http://127.0.0.1:8000/passes/create/ -H 'Content-Type: application/json' -d '{{"is_valid": true}}'
curl -X DELETE http://127.0.0.1:8000/passes/all/
{"=" * 60}""")


def main():
    print("Starting Parking Validation Django Server...")
    setup_django()
    if not check_database():
        sys.exit(1)
    create_sample_data()
    print_api_info()
    print("\nStarting Django development server...")
    try:
        # Use Django's management command to start the server
        execute_from_command_line(["app.py", "runserver", "127.0.0.1:8000", "--verbosity=1"])
    except KeyboardInterrupt:
        print("\n\nServer stopped. Goodbye! 👋")
    except Exception as e:
        print(f"\nError starting server: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
