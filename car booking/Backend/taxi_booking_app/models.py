from django.db import models

class Customer(models.Model):
    customer_id = models.IntegerField(unique=True)
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.CharField(max_length=200)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.full_name

class Driver(models.Model):
    driver_id = models.IntegerField(unique=True)
    driver_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    license_number = models.CharField(max_length=50)
    experience = models.IntegerField()
    availability = models.CharField(max_length=20, default='Available')

    def __str__(self):
        return self.driver_name

class Vehicle(models.Model):
    vehicle_id = models.IntegerField(unique=True)
    driver_name = models.CharField(max_length=100)
    vehicle_type = models.CharField(max_length=50)
    vehicle_number = models.CharField(max_length=50)
    seating_capacity = models.IntegerField()
    model = models.CharField(max_length=100)

    def __str__(self):
        return self.vehicle_number

class Booking(models.Model):
    booking_id = models.IntegerField(unique=True)
    customer_name = models.CharField(max_length=100)
    driver_name = models.CharField(max_length=100)
    pickup_location = models.CharField(max_length=100)
    drop_location = models.CharField(max_length=100)
    booking_date = models.DateField()
    fare = models.DecimalField(max_digits=10, decimal_places=2)
    ride_status = models.CharField(max_length=20, default='Requested')

    def __str__(self):
        return f"Booking {self.booking_id}"

class Payment(models.Model):
    payment_id = models.IntegerField(unique=True)
    booking_id = models.IntegerField()
    customer_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20)
    payment_status = models.CharField(max_length=20, default='Pending')
    transaction_id = models.CharField(max_length=100)
    payment_date = models.DateField()

    def __str__(self):
        return f"Payment {self.payment_id}"
