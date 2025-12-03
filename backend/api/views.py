# from rest_framework.response import Response
# from rest_framework.decorators import api_view
# from .serializers import ProfileSerializer

# @api_view(['POST'])
# def save_profile(request):
#     serializer = ProfileSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response({"message": "Profile Saved"})
#     return Response(serializer.errors, status=400)

import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def save_profile(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            print("DATA:", data)

            return JsonResponse({"message": "Profile saved successfully"}, status=200)

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    # ====== ADD THIS FOR GET REQUEST ======
    if request.method == "GET":
        return JsonResponse({"message": "Send data using POST only"}, status=200)