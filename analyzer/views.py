from django.http import JsonResponse
from .services import analyze_csv
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def upload_csv(request):
    print("✅ upload_csv VIEW CALLED")

    if request.method == "POST":

        uploaded_file = request.FILES["csv_file"]

        dashboard_data = analyze_csv(uploaded_file)

        return JsonResponse(dashboard_data)

    return JsonResponse(
        {"error": "POST request required"},
        status=400
    )
