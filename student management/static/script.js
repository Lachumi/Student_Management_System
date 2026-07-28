function validateForm() {
    let name = document.getElementById("name").value.trim();
    let roll = document.getElementById("roll").value.trim();

    // Check empty fields
    if (name === "" || roll === "") {
        alert("Please fill all fields.");
        return false;
    }

    // Name should contain only letters and spaces
    let namePattern = /^[A-Za-z ]+$/;
    if (!namePattern.test(name)) {
        alert("Student name should contain only letters.");
        return false;
    }

    // Roll number should contain only numbers
    let rollPattern = /^[0-9]+$/;
    if (!rollPattern.test(roll)) {
        alert("Roll number should contain only numbers.");
        return false;
    }

    return true;
}