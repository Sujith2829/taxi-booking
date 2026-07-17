from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Customer, Driver, Vehicle, Booking, Payment
import json


def get_json_body(request):
    return json.loads(request.body.decode('utf-8'))

@csrf_exempt
def customer_list(request):
    if request.method == 'GET':
        customers = list(Customer.objects.values())
        return JsonResponse(customers, safe=False)
    elif request.method == 'POST':
        data = get_json_body(request)
        Customer.objects.create(**data)
        return JsonResponse({'message': 'Customer added'}, status=201)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def customer_detail(request, pk):
    try:
        customer = Customer.objects.get(pk=pk)
    except Customer.DoesNotExist:
        return JsonResponse({'error': 'Customer not found'}, status=404)
    if request.method == 'PUT':
        data = get_json_body(request)
        for key, value in data.items():
            setattr(customer, key, value)
        customer.save()
        return JsonResponse({'message': 'Customer updated'})
    elif request.method == 'DELETE':
        customer.delete()
        return JsonResponse({'message': 'Customer deleted'})
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def driver_list(request):
    if request.method == 'GET':
        drivers = list(Driver.objects.values())
        return JsonResponse(drivers, safe=False)
    elif request.method == 'POST':
        data = get_json_body(request)
        Driver.objects.create(**data)
        return JsonResponse({'message': 'Driver added'}, status=201)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def driver_detail(request, pk):
    try:
        driver = Driver.objects.get(pk=pk)
    except Driver.DoesNotExist:
        return JsonResponse({'error': 'Driver not found'}, status=404)
    if request.method == 'PUT':
        data = get_json_body(request)
        for key, value in data.items():
            setattr(driver, key, value)
        driver.save()
        return JsonResponse({'message': 'Driver updated'})
    elif request.method == 'DELETE':
        driver.delete()
        return JsonResponse({'message': 'Driver deleted'})
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def vehicle_list(request):
    if request.method == 'GET':
        vehicles = list(Vehicle.objects.values())
        return JsonResponse(vehicles, safe=False)
    elif request.method == 'POST':
        data = get_json_body(request)
        Vehicle.objects.create(**data)
        return JsonResponse({'message': 'Vehicle added'}, status=201)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def vehicle_detail(request, pk):
    try:
        vehicle = Vehicle.objects.get(pk=pk)
    except Vehicle.DoesNotExist:
        return JsonResponse({'error': 'Vehicle not found'}, status=404)
    if request.method == 'PUT':
        data = get_json_body(request)
        for key, value in data.items():
            setattr(vehicle, key, value)
        vehicle.save()
        return JsonResponse({'message': 'Vehicle updated'})
    elif request.method == 'DELETE':
        vehicle.delete()
        return JsonResponse({'message': 'Vehicle deleted'})
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def booking_list(request):
    if request.method == 'GET':
        bookings = list(Booking.objects.values())
        return JsonResponse(bookings, safe=False)
    elif request.method == 'POST':
        data = get_json_body(request)
        Booking.objects.create(**data)
        return JsonResponse({'message': 'Booking added'}, status=201)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def booking_detail(request, pk):
    try:
        booking = Booking.objects.get(pk=pk)
    except Booking.DoesNotExist:
        return JsonResponse({'error': 'Booking not found'}, status=404)
    if request.method == 'PUT':
        data = get_json_body(request)
        for key, value in data.items():
            setattr(booking, key, value)
        booking.save()
        return JsonResponse({'message': 'Booking updated'})
    elif request.method == 'DELETE':
        booking.delete()
        return JsonResponse({'message': 'Booking deleted'})
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def payment_list(request):
    if request.method == 'GET':
        payments = list(Payment.objects.values())
        return JsonResponse(payments, safe=False)
    elif request.method == 'POST':
        data = get_json_body(request)
        Payment.objects.create(**data)
        return JsonResponse({'message': 'Payment added'}, status=201)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def payment_detail(request, pk):
    try:
        payment = Payment.objects.get(pk=pk)
    except Payment.DoesNotExist:
        return JsonResponse({'error': 'Payment not found'}, status=404)
    if request.method == 'PUT':
        data = get_json_body(request)
        for key, value in data.items():
            setattr(payment, key, value)
        payment.save()
        return JsonResponse({'message': 'Payment updated'})
    elif request.method == 'DELETE':
        payment.delete()
        return JsonResponse({'message': 'Payment deleted'})
    return JsonResponse({'error': 'Method not allowed'}, status=405)
