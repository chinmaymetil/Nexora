document.addEventListener("DOMContentLoaded", function () {
    const hero = document.querySelector(".hero-section");

    if (!hero) return;

    // Generate floating bubbles automatically.
    for (let i = 0; i < 12; i++) {
        const bubble = document.createElement("div");
        bubble.className = "bubble generated-bubble";

        const size = Math.floor(Math.random() * 35) + 12;

        bubble.style.width = size + "px";
        bubble.style.height = size + "px";
        bubble.style.left = Math.random() * 95 + "%";
        bubble.style.top = Math.random() * 90 + "%";
        bubble.style.animationDuration =
            (Math.random() * 6 + 5) + "s";
        bubble.style.animationDelay =
            (Math.random() * 3) + "s";

        hero.appendChild(bubble);
    }
});