document.addEventListener("DOMContentLoaded", function () {

    // ==========================================
    // DARK MODE
    // ==========================================

    const themeToggle = document.getElementById("themeToggle");
    const themeIcon = document.getElementById("themeIcon");

    if (!themeToggle) {
        return;
    }

    // Load saved theme
    const savedTheme = localStorage.getItem("theme");

    if (savedTheme === "dark") {

        document.body.setAttribute("data-theme", "dark");

        if (themeIcon) {
            themeIcon.className = "bi bi-sun-fill";
        }

    } else {

        document.body.setAttribute("data-theme", "light");

        if (themeIcon) {
            themeIcon.className = "bi bi-moon-stars-fill";
        }
    }


    // Toggle theme
    themeToggle.addEventListener("click", function () {

        const currentTheme =
            document.body.getAttribute("data-theme");

        if (currentTheme === "dark") {

            // Switch to light
            document.body.setAttribute("data-theme", "light");

            localStorage.setItem("theme", "light");

            if (themeIcon) {
                themeIcon.className = "bi bi-moon-stars-fill";
            }

        } else {

            // Switch to dark
            document.body.setAttribute("data-theme", "dark");

            localStorage.setItem("theme", "dark");

            if (themeIcon) {
                themeIcon.className = "bi bi-sun-fill";
            }
        }

    });


    // ==========================================
    // MOBILE NAVIGATION
    // ==========================================

    const menuToggle = document.getElementById("menuToggle");
    const navbarMenu = document.getElementById("navbarMenu");

    if (menuToggle && navbarMenu) {

        menuToggle.addEventListener("click", function () {

            navbarMenu.classList.toggle("active");

        });
    }


    // ==========================================
    // CLOSE MOBILE MENU AFTER CLICK
    // ==========================================

    const navLinks = document.querySelectorAll(".nav-link");

    navLinks.forEach(function (link) {

        link.addEventListener("click", function () {

            if (navbarMenu) {
                navbarMenu.classList.remove("active");
            }

        });

    });


    // ==========================================
    // PREDICTION FORM VALIDATION
    // ==========================================

    const predictionForm =
        document.getElementById("predictionForm");

    if (predictionForm) {

        predictionForm.addEventListener("submit", function (event) {

            const inputs =
                predictionForm.querySelectorAll("input, select");

            let valid = true;

            inputs.forEach(function (input) {

                if (input.hasAttribute("required") &&
                    input.value.trim() === "") {

                    valid = false;

                    input.classList.add("input-error");

                } else {

                    input.classList.remove("input-error");

                }

            });

            if (!valid) {

                event.preventDefault();

                alert("Please fill all required fields.");

            }

        });

    }


    // ==========================================
    // REMOVE INPUT ERROR WHEN USER TYPES
    // ==========================================

    const formInputs =
        document.querySelectorAll("input, select");

    formInputs.forEach(function (input) {

        input.addEventListener("input", function () {

            if (input.value.trim() !== "") {
                input.classList.remove("input-error");
            }

        });

        input.addEventListener("change", function () {

            if (input.value.trim() !== "") {
                input.classList.remove("input-error");
            }

        });

    });


    // ==========================================
    // HISTORY SEARCH
    // ==========================================

    const historySearch =
        document.getElementById("historySearch");

    const historyRows =
        document.querySelectorAll(".history-row");

    if (historySearch && historyRows.length > 0) {

        historySearch.addEventListener("input", function () {

            const searchText =
                historySearch.value.toLowerCase().trim();

            historyRows.forEach(function (row) {

                const rowText =
                    row.textContent.toLowerCase();

                if (rowText.includes(searchText)) {

                    row.style.display = "";

                } else {

                    row.style.display = "none";

                }

            });

        });

    }


    // ==========================================
    // DELETE CONFIRMATION
    // ==========================================

    const deleteButtons =
        document.querySelectorAll(".btn-delete-history");

    deleteButtons.forEach(function (button) {

        button.addEventListener("click", function (event) {

            const confirmed =
                confirm("Are you sure you want to delete this prediction?");

            if (!confirmed) {

                event.preventDefault();

            }

        });

    });


    // ==========================================
    // AUTO HIDE FLASH MESSAGES
    // ==========================================

    const flashMessages =
        document.querySelectorAll(".flash-message");

    flashMessages.forEach(function (message) {

        setTimeout(function () {

            message.style.opacity = "0";

            setTimeout(function () {
                message.remove();
            }, 500);

        }, 4000);

    });


    // ==========================================
    // CURRENT YEAR
    // ==========================================

    const yearElements =
        document.querySelectorAll(".current-year");

    yearElements.forEach(function (element) {

        element.textContent =
            new Date().getFullYear();

    });

});
document.addEventListener("DOMContentLoaded", function () {

    const themeToggle = document.getElementById("themeToggle");

    if (!themeToggle) {
        console.log("Dark mode button not found");
        return;
    }

    // Load saved theme
    const savedTheme = localStorage.getItem("theme");

    if (savedTheme === "dark") {
        document.body.classList.add("dark-mode");
        themeToggle.innerHTML = "☀️";
    } else {
        themeToggle.innerHTML = "🌙";
    }

    // Toggle dark mode
    themeToggle.addEventListener("click", function () {

        document.body.classList.toggle("dark-mode");

        if (document.body.classList.contains("dark-mode")) {

            localStorage.setItem("theme", "dark");
            themeToggle.innerHTML = "☀️";

        } else {

            localStorage.setItem("theme", "light");
            themeToggle.innerHTML = "🌙";

        }

    });

});