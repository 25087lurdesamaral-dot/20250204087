function toggleMenu() {
    const menu = document.getElementById("navMenu");
    menu.classList.toggle("active");
}

document.querySelectorAll("#navMenu a").forEach(link => {
    link.addEventListener("click", () => {
        document.getElementById("navMenu").classList.remove("active");
    });
});

document.addEventListener("DOMContentLoaded", function () {
    const bars = document.querySelectorAll(".progress-bar");

    bars.forEach(bar => {
        let value = Number(bar.dataset.width);
        value = Math.min(100, Math.max(0, value));
        bar.style.width = value + "%";
    });
});