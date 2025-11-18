
function registerUser() {
    // Get the username and password from the form
    var username = document.getElementById("username").value;
    var password = document.getElementById("password").value;
    if (username && password) {
        // Assuming registration is successful, redirect to the home page
        alert('Registration successful! Redirecting to the home page.');
        window.location.href = "http://127.0.0.1:5500/cources.html"; // Replace 'home.html' with the actual home page URL
    } else {
        alert('Please fill in both username and password.');
    }
    }

    // Check if the user is already registered (you can replace this with your actual logic)
    var isUserRegistered = checkUserRegistration(username);

    // Display a message based on whether the user is registered or not
    var statusMessage = document.getElementById("statusMessage");

    if (isUserRegistered) {
        statusMessage.innerHTML = "User already registered. Please login.";
    } else {
        statusMessage.innerHTML = "Registration successful!";
        // You can add additional logic here, such as storing the user data
    }
    
 
    



