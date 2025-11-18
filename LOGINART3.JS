if (username && password) {
    // Assuming registration is successful, redirect to the home page
    alert('Registration successful! Redirecting to the home page.');
    window.location.href = "http://127.0.0.1:5500/s3.html"; // Replace 'home.html' with the actual home page URL
} else {
    alert('Please fill in both username and password.');
}
}
if (!username.trim() || !password.trim()) {
    console.log('Username and password are required');
    return 'Username and password are required';
}


// Check if the user is registered (replace this with your actual authentication logic)
var isUserRegistered = checkUserRegistration(username, password);

// Display a message based on whether the login is successful or not
if (isUserRegistered) {
    displayStatus("Login successful!");
    // You can redirect or perform additional login logic here
} else {
    displayStatus("Invalid username or password. Please try again or register.");
}


function checkUserRegistration(username, password) {
// Replace this with your actual logic to check if the user is registered
// For simplicity, we'll use a dummy function that always returns true
return true;
}





