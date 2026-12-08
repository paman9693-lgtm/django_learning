from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt


# Create your views here.
from .models import abc1
import json

@csrf_exempt
def insert_data(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        abc1.objects.create(
            id=data['id'],
            name=data['name'],
            city=data['city'],
            email=data['email'],
            mobno=data['mobno'],
            contact=data['contact']
        )
     
        return JsonResponse({"done": "done"})


@csrf_exempt
def get_data(request):
    data = list(abc1.objects.all().values())
    return JsonResponse(data, safe=False)



@csrf_exempt
def update_data(request, id):
    if request.method == 'PUT':
        record = abc1.objects.get(id=id)
        get_record = json.loads(request.body)

        record.name = get_record['name']
        record.city = get_record['city']
        record.email = get_record['email']
        record.mobno = get_record['mobno']
        record.contact = get_record['contact']

        record.save()
        return HttpResponse("done")



