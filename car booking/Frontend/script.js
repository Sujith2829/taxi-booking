const API_BASE = 'http://127.0.0.1:8000';

async function postJson(url, payload) {
  const response = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  return response.json();
}

async function loadDrivers() {
  const response = await fetch(`${API_BASE}/drivers/`);
  const data = await response.json();
  const container = document.getElementById('driversList');
  if (container) {
    container.innerHTML = data.map(item => `<div class="item">${item.driver_name} - ${item.availability} - ${item.phone}</div>`).join('');
  }
}

async function loadHistory() {
  const response = await fetch(`${API_BASE}/bookings/`);
  const data = await response.json();
  const container = document.getElementById('historyList');
  if (container) {
    container.innerHTML = data.map(item => `<div class="item">${item.customer_name} | ${item.pickup_location} → ${item.drop_location} | ${item.ride_status}</div>`).join('');
  }
}

function renderDashboard() {
  const container = document.getElementById('dashboardSummary');
  if (container) {
    container.innerHTML = '<div class="item">Total Rides: 3</div><div class="item">Completed Rides: 2</div><div class="item">Upcoming Rides: 1</div><div class="item">Payment History: Paid</div>';
  }
}

function renderDriverDashboard() {
  const container = document.getElementById('driverDashboard');
  if (container) {
    container.innerHTML = '<div class="item">Assigned Rides: 2</div><div class="item">Completed Trips: 1</div><div class="item">Earnings: $350</div><div class="item">Availability: Available</div>';
  }
}

function renderAdminDashboard() {
  const container = document.getElementById('adminDashboard');
  if (container) {
    container.innerHTML = '<div class="item">Customers: 1</div><div class="item">Drivers: 1</div><div class="item">Vehicles: 1</div><div class="item">Bookings: 1</div><div class="item">Payments: 1</div>';
  }
}

if (document.getElementById('registerForm')) {
  document.getElementById('registerForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const payload = {
      customer_id: Number(document.getElementById('customer_id').value),
      full_name: document.getElementById('full_name').value,
      email: document.getElementById('email').value,
      phone: document.getElementById('phone').value,
      address: document.getElementById('address').value,
      password: document.getElementById('password').value
    };
    const result = await postJson(`${API_BASE}/customers/add/`, payload);
    alert(result.message || 'Registered');
  });
}

if (document.getElementById('bookingForm')) {
  document.getElementById('bookingForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const payload = {
      booking_id: Number(document.getElementById('booking_id').value),
      customer_name: document.getElementById('customer_name').value,
      driver_name: document.getElementById('driver_name').value,
      pickup_location: document.getElementById('pickup_location').value,
      drop_location: document.getElementById('drop_location').value,
      booking_date: document.getElementById('booking_date').value,
      fare: Number(document.getElementById('fare').value),
      ride_status: document.getElementById('ride_status').value
    };
    const result = await postJson(`${API_BASE}/bookings/add/`, payload);
    alert(result.message || 'Booking created');
  });
}

if (document.getElementById('paymentForm')) {
  document.getElementById('paymentForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const payload = {
      payment_id: Number(document.getElementById('payment_id').value),
      booking_id: Number(document.getElementById('booking_id').value),
      customer_name: document.getElementById('customer_name').value,
      amount: Number(document.getElementById('amount').value),
      payment_method: document.getElementById('payment_method').value,
      payment_status: document.getElementById('payment_status').value,
      transaction_id: document.getElementById('transaction_id').value,
      payment_date: document.getElementById('payment_date').value
    };
    const result = await postJson(`${API_BASE}/payments/add/`, payload);
    alert(result.message || 'Payment recorded');
  });
}

if (document.getElementById('driversList')) {
  loadDrivers();
}

if (document.getElementById('historyList')) {
  loadHistory();
}

if (document.getElementById('dashboardSummary')) {
  renderDashboard();
}

if (document.getElementById('driverDashboard')) {
  renderDriverDashboard();
}

if (document.getElementById('adminDashboard')) {
  renderAdminDashboard();
}
