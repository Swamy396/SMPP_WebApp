from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view 
from .models import UserRegistration
import json

# Create your views here.

@api_view(['POST'])
def register(request):
    try:
        data = json.loads(request.body)
        first_name = data.get("fname")
        last_name = data.get("lname")
        email = data.get("email")
        mobile_number = data.get("pnumber")
        country = data.get("country")

        if UserRegistration.objects.filter(email=email).exists():
            return JsonResponse({"error": "User already exists"})

        user = UserRegistration.objects.create(
            first_name=first_name,
            last_name=last_name,
            email = email,
            mobile_number = mobile_number,
            country = country
        )

        return JsonResponse({"message": "User created successfully"})
    
    except Exception as e:
        return JsonResponse({'error':str(e)})


