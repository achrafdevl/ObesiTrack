from pathlib import Path

# Directory where we want to create the files
output_dir = Path("obesity_frontend")
output_dir.mkdir(parents=True, exist_ok=True)

# Define all the files and their contents
files = {
    "index.html": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Obesity Risk Predictor</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-100 text-gray-800 flex flex-col items-center justify-center min-h-screen">
  <div class="text-center">
    <h1 class="text-4xl font-bold mb-4">Welcome to Obesity Risk Predictor</h1>
    <p class="mb-6">Please log in or register to continue.</p>
    <div class="space-x-4">
      <a href="login.html" class="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700">Login</a>
      <a href="register.html" class="px-6 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700">Register</a>
    </div>
  </div>
</body>
</html>""",

    "login.html": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Login</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-100 flex items-center justify-center h-screen">
  <form class="bg-white p-6 rounded shadow-md w-80" onsubmit="login(event)">
    <h2 class="text-2xl font-bold mb-4">Login</h2>
    <input type="text" id="username" placeholder="Username" class="w-full mb-3 p-2 border rounded">
    <input type="password" id="password" placeholder="Password" class="w-full mb-3 p-2 border rounded">
    <button type="submit" class="w-full bg-blue-600 text-white p-2 rounded">Login</button>
  </form>
  <script>
    async function login(e) {
      e.preventDefault();
      const username = document.getElementById('username').value;
      const password = document.getElementById('password').value;
      const response = await fetch('http://localhost:8000/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams({ username, password })
      });
      if (response.ok) {
        const data = await response.json();
        localStorage.setItem('token', data.access_token);
        window.location.href = 'predict.html';
      } else {
        alert('Login failed');
      }
    }
  </script>
</body>
</html>""",

    "register.html": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Register</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-100 flex items-center justify-center h-screen">
  <form class="bg-white p-6 rounded shadow-md w-80" onsubmit="registerUser(event)">
    <h2 class="text-2xl font-bold mb-4">Register</h2>
    <input type="text" id="username" placeholder="Username" class="w-full mb-3 p-2 border rounded">
    <input type="email" id="email" placeholder="Email" class="w-full mb-3 p-2 border rounded">
    <input type="password" id="password" placeholder="Password" class="w-full mb-3 p-2 border rounded">
    <button type="submit" class="w-full bg-green-600 text-white p-2 rounded">Register</button>
  </form>
  <script>
    async function registerUser(e) {
      e.preventDefault();
      const username = document.getElementById('username').value;
      const email = document.getElementById('email').value;
      const password = document.getElementById('password').value;
      const response = await fetch('http://localhost:8000/users/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, email, password })
      });
      if (response.ok) {
        alert('Registration successful! Please log in.');
        window.location.href = 'login.html';
      } else {
        alert('Registration failed');
      }
    }
  </script>
</body>
</html>""",

    "predict.html": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Predict</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
</head>
<body class="bg-gray-100 p-6">
  <h2 class="text-2xl font-bold mb-4">Make a Prediction</h2>
  <form class="bg-white p-6 rounded shadow-md w-96" onsubmit="predict(event)">
    <input type="number" id="age" placeholder="Age" class="w-full mb-3 p-2 border rounded">
    <input type="number" id="fcvc" placeholder="FCVC" class="w-full mb-3 p-2 border rounded">
    <button type="submit" class="w-full bg-blue-600 text-white p-2 rounded">Predict</button>
  </form>
  <canvas id="probChart" class="mt-6"></canvas>
  <script>
    async function predict(e) {
      e.preventDefault();
      const token = localStorage.getItem('token');
      const response = await fetch('http://localhost:8000/predictions/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({ age: document.getElementById('age').value, FCVC: document.getElementById('fcvc').value })
      });
      if (response.ok) {
        const data = await response.json();
        const ctx = document.getElementById('probChart').getContext('2d');
        new Chart(ctx, {
          type: 'bar',
          data: {
            labels: Object.keys(data.probabilities),
            datasets: [{
              label: 'Prediction Probabilities',
              data: Object.values(data.probabilities),
              backgroundColor: 'rgba(54, 162, 235, 0.5)'
            }]
          }
        });
        alert('Predicted category: ' + data.predicted_class);
      } else {
        alert('Prediction failed');
      }
    }
  </script>
</body>
</html>"""
}

# Write each file
for filename, content in files.items():
    (output_dir / filename).write_text(content, encoding="utf-8")

output_dir.absolute()
