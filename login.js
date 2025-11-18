
    
function loginUser() {
    // Get the username and password from the form
    var username = document.getElementById("username").value;
    var password = document.getElementById("password").value;
    if (username && password) {
        // Assuming login is successful, redirect to the home page
        alert('Login successful! Redirecting to the cources');
        window.location.href = 'http://127.0.0.1:5500/cources.html'; // 
    } else {
        alert('Please fill in both username and password.');
    }
}