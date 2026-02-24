function login() {
    var username = document.getElementById("username").value;
    var password = document.getElementById("password").value;

    if (username === "admin" && password === "1234") {
        document.getElementById("message").innerHTML = "Login successfully";
        document.getElementById("message").style.color = "green";
    }
    else {
        document.getElementById("message").innerHTML = "invaild login";
        document.getElementById("message").style.color = "red";

    }

}