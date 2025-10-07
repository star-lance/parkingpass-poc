from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, get_object_or_404
from .models import ParkingPass
import json
import uuid


def index(request):
    """GET / - Home page with basic info about the parking validation API"""
    return JsonResponse(
        {
            "message": "Parking Validation API",
            "endpoints": {
                "list_passes": "GET /passes/",
                "create_pass": "POST /passes/",
                "get_pass": "GET /passes/<uuid>/",
                "delete_pass": "DELETE /passes/<uuid>/",
                "delete_all_passes": "DELETE /passes/all/",
                "health": "GET /health/",
            },
        }
    )


def health(request):
    """GET /health/ - Health check endpoint"""
    return JsonResponse({"status": "healthy"})


def list_passes(request):
    """GET /passes/ - List all parking passes"""
    if request.method != "GET":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    passes = ParkingPass.objects.all().order_by("-created_at")

    passes_data = [
        {
            "uuid": str(p.uuid),
            "is_valid": p.is_valid,
            "created_at": p.created_at.isoformat(),
            "expires_at": p.expires_at.isoformat() if p.expires_at else None,
            "status": "valid" if p.is_valid else "invalid",
        }
        for p in passes
    ]

    return JsonResponse({"passes": passes_data, "total": len(passes_data)})


@csrf_exempt
def create_pass(request):
    """POST /passes/ - Create a new parking pass"""
    if request.method != "POST":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    try:
        data = json.loads(request.body) if request.body else {}
        is_valid = data.get("is_valid", True)

        parking_pass = ParkingPass.objects.create(is_valid=is_valid)

        return JsonResponse(
            {
                "uuid": str(parking_pass.uuid),
                "is_valid": parking_pass.is_valid,
                "created_at": parking_pass.created_at.isoformat(),
                "message": "Parking pass created successfully",
            },
            status=201,
        )

    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON data"}, status=400)
    except Exception as e:
        return JsonResponse({"error": f"Failed to create parking pass: {str(e)}"}, status=500)


def get_pass(request, pass_uuid):
    """GET /passes/<uuid>/ - Get parking pass info and render colored HTML page"""
    if request.method != "GET":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    try:
        # Convert string to UUID to validate format
        uuid_obj = uuid.UUID(str(pass_uuid))

        try:
            parking_pass = ParkingPass.objects.get(uuid=uuid_obj)
            if parking_pass.is_valid:
                return render(request, "parking/valid.html")
            else:
                return render(request, "parking/invalid.html")
        except ParkingPass.DoesNotExist:
            # Non-existent passes are treated as invalid
            return render(request, "parking/invalid.html")

    except ValueError:
        return JsonResponse({"error": "Invalid UUID format"}, status=400)


@csrf_exempt
def delete_pass(request, pass_uuid):
    """DELETE /passes/<uuid>/ - Delete a specific parking pass"""
    if request.method != "DELETE":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    try:
        # Convert string to UUID to validate format
        uuid_obj = uuid.UUID(str(pass_uuid))
        parking_pass = get_object_or_404(ParkingPass, uuid=uuid_obj)
        parking_pass.delete()
        return JsonResponse({"message": "Parking pass deleted successfully"})

    except ValueError:
        return JsonResponse({"error": "Invalid UUID format"}, status=400)
    except ParkingPass.DoesNotExist:
        return JsonResponse({"error": "Parking pass not found"}, status=404)


@csrf_exempt
def delete_all_passes(request):
    """DELETE /passes/all/ - Delete all parking passes"""
    if request.method != "DELETE":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    try:
        count = ParkingPass.objects.count()
        ParkingPass.objects.all().delete()

        return JsonResponse(
            {
                "message": f"Successfully deleted {count} parking passes",
                "deleted_count": count,
            }
        )

    except Exception as e:
        return JsonResponse({"error": f"Failed to delete passes: {str(e)}"}, status=500)
