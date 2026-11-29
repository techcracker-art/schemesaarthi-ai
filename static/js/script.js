
document.addEventListener("DOMContentLoaded", function () {

    // Mobile navigation
    const menuToggle = document.getElementById("menuToggle");
    const navLinks = document.getElementById("navLinks");

    if (menuToggle && navLinks) {
        menuToggle.addEventListener("click", function () {
            const isOpen = navLinks.classList.toggle("active");
            menuToggle.setAttribute("aria-expanded", isOpen);
        });

        document.querySelectorAll(".nav-links a").forEach(link => {
            link.addEventListener("click", function () {
                navLinks.classList.remove("active");
                menuToggle.setAttribute("aria-expanded", "false");
            });
        });
    }

    // Search functionality
    const searchForm = document.getElementById("schemeSearch");
    const searchInput = document.getElementById("searchInput");
    const searchMessage = document.getElementById("searchMessage");

    if (searchForm && searchInput && searchMessage) {

        searchForm.addEventListener("submit", function (event) {

            event.preventDefault();

            const query = searchInput.value.trim();

            if (query === "") {
                searchMessage.textContent =
                    "Please enter a scheme name or area of interest.";
                return;
            }

            searchMessage.textContent =
                "Your search for '" + query +
                "' is ready. Government scheme database integration is coming next!";

        });

    } else {
        console.error("Scheme search elements were not found.");
    }

    console.log("SchemeSaarthi AI JavaScript loaded successfully.");

});
