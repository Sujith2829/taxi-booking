# Taxi Booking Application

A simple taxi booking system built with Django REST API as the backend and HTML/CSS/JavaScript for the frontend.

## Features
- Customer registration and management
- Driver management and availability
- Vehicle management
- Ride booking and ride history
- Payment handling
- Customer, driver, and admin dashboard pages

## Structure
- Backend/: Django project and REST API
- Frontend/: HTML, CSS, and JavaScript pages

## Run the project
1. Open a terminal in the Backend folder.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Run database migrations:
   - `python manage.py migrate`
4. Start the server:
   - `python manage.py runserver 8000`
5. Open the frontend pages from the Frontend folder in your browser.

## API Endpoints
- Customers: `/customers/`, `/customers/add/`, `/customers/update/<id>/`, `/customers/delete/<id>/`
- Drivers: `/drivers/`, `/drivers/add/`, `/drivers/update/<id>/`, `/drivers/delete/<id>/`
- Vehicles: `/vehicles/`, `/vehicles/add/`, `/vehicles/update/<id>/`, `/vehicles/delete/<id>/`
- Bookings: `/bookings/`, `/bookings/add/`, `/bookings/update/<id>/`, `/bookings/delete/<id>/`
- Payments: `/payments/`, `/payments/add/`, `/payments/update/<id>/`, `/payments/delete/<id>/`
