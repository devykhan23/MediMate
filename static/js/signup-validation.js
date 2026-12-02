
document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("signupForm");

    form.addEventListener("submit", function (event) {

        const username = document.getElementById("id_username").value.trim();
        const password1 = document.getElementById("id_password1").value;
        const password2 = document.getElementById("id_password2").value;

        let errorMessage = "";

        if (username === "") {
            errorMessage = "Username is required.";
        }
        else if (username.length < 3) {
            errorMessage = "Username must contain at least 3 characters.";
        }
        else if (password1.length < 8) {
            errorMessage = "Password must contain at least 8 characters.";
        }
        else if (password1 !== password2) {
            errorMessage = "Passwords do not match.";
        }

        if (errorMessage !== "") {
            event.preventDefault();
            alert(errorMessage);
        }
        else {
            alert("Registration form validated successfully!");
        }

    });

});
