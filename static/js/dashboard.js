
// SchemeSaarthi AI Dashboard

// Mobile sidebar toggle
const menuButton = document.getElementById("menuButton");
const sidebar = document.getElementById("sidebar");

if (menuButton && sidebar) {
    menuButton.addEventListener("click", function () {
        sidebar.classList.toggle("open");
    });
}

// Close sidebar after selecting a navigation link on mobile
const navLinks = document.querySelectorAll(".nav-link");

navLinks.forEach(function (link) {
    link.addEventListener("click", function () {
        if (window.innerWidth <= 700) {
            sidebar.classList.remove("open");
        }
    });
});

// Scheme discovery placeholder
const schemeButton = document.getElementById("schemeButton");

if (schemeButton) {
    schemeButton.addEventListener("click", function () {
        alert("Government scheme discovery is coming soon!");
    });
}
