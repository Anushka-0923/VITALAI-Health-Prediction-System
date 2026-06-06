document.addEventListener("DOMContentLoaded", function () {

    // Card animation
    const cards = document.querySelectorAll(".card");

    cards.forEach(card => {

        card.style.opacity = "0";
        card.style.transform = "translateY(30px)";

        setTimeout(() => {

            card.style.transition = "0.7s ease";
            card.style.opacity = "1";
            card.style.transform = "translateY(0)";

        }, 100);

    });

    // Form validation
    const form = document.getElementById("patientForm");

    if (form) {

        form.addEventListener("submit", function (e) {

            const inputs =
            form.querySelectorAll("input");

            let valid = true;

            // DOB future-date validation
            const dob =
            document.querySelector('input[name="dob"]');

            const selectedDate =
            new Date(dob.value);

            const today =
            new Date();

            if (selectedDate > today) {
                valid = false;
            }

            inputs.forEach(input => {

                if (input.value.trim() === "") {
                    valid = false;
                }

            });

            const warning =
            document.getElementById("warningMessage");

            if (!valid) {

                e.preventDefault();
                warning.style.display = "block";

            }
            else {

                warning.style.display = "none";

            }

        });

    }

});