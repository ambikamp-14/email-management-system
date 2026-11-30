document.addEventListener("DOMContentLoaded", function () {

    // Mobile sidebar menu

    const menuToggle = document.getElementById("menuToggle");

    const sidebar = document.querySelector(".sidebar");

    if (menuToggle && sidebar) {

        menuToggle.addEventListener("click", function () {

            sidebar.classList.toggle("open");

        });

    }


    // Confirm before permanent deletion

    const deleteLinks = document.querySelectorAll(
        'a[href*="permanent-delete"]'
    );

    deleteLinks.forEach(function (link) {

        link.addEventListener("click", function (event) {

            const confirmed = confirm(
                "Are you sure you want to permanently delete this email?"
            );

            if (!confirmed) {

                event.preventDefault();

            }

        });

    });


    // Automatically hide notifications

    const alerts = document.querySelectorAll(".message-alert");

    alerts.forEach(function (alert) {

        setTimeout(function () {

            alert.style.display = "none";

        }, 5000);

    });

});