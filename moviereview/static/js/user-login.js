function validateLogin() {

    let username = document.getElementById("username").value.trim();
    let password = document.getElementById("password").value.trim();

    // Username check
    if (username === "") {
        alert("Please enter your username");
        return false;
    }

    // Password check
    if (password === "") {
        alert("Please enter your password");
        return false;
    }

    if (password.length < 6) {
        alert("Password must be at least 6 characters");
        return false;
    }

    alert("Login Successful!");
    return true;
}
