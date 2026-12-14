// ===== Settings: change these to your real details =====

// ===== Footer year =====
document.getElementById("year").textContent = new Date().getFullYear();

// ===== Sticky navbar style =====
var nav = document.getElementById("nav");
window.addEventListener("scroll", function () {
    nav.classList.toggle("scrolled", window.scrollY > 20);
});

// ===== Mobile menu =====
var burger = document.getElementById("burger");
var menu = document.getElementById("menu");
burger.addEventListener("click", function () {
    var open = menu.classList.toggle("open");
    burger.classList.toggle("open", open);
    burger.setAttribute("aria-expanded", open);
});
menu.querySelectorAll("a").forEach(function (a) {
    a.addEventListener("click", function () {
        menu.classList.remove("open");
        burger.classList.remove("open");
        burger.setAttribute("aria-expanded", "false");
    });
});

// ===== Highlight active menu link while scrolling =====
var links = menu.querySelectorAll("a");
var sections = Array.prototype.map.call(links, function (a) {
    return document.querySelector(a.getAttribute("href"));
});
function setActive() {
    var pos = window.scrollY + 120,
        current = -1;
    sections.forEach(function (s, i) {
        if (s && s.offsetTop <= pos) current = i;
    });
    links.forEach(function (a, i) {
        a.classList.toggle("active", i === current);
    });
}
window.addEventListener("scroll", setActive);
setActive();

// ===== Scroll reveal animation =====
var io = new IntersectionObserver(
    function (entries) {
        entries.forEach(function (e) {
            if (e.isIntersecting) {
                e.target.classList.add("show");
                io.unobserve(e.target);
            }
        });
    },
    { threshold: 0.12 },
);
document.querySelectorAll(".reveal").forEach(function (el) {
    io.observe(el);
});

// ===== Typing effect in hero =====
var roles = [
    "Full Stack Java Developer",
    "AI Full Stack Developer",
    "Spring Boot + React Developer",
];
var typed = document.getElementById("typed");
var r = 0,
    c = 0,
    deleting = false;
(function type() {
    var word = roles[r];
    c += deleting ? -1 : 1;
    typed.textContent = word.slice(0, c);
    var delay = deleting ? 40 : 90;
    if (!deleting && c === word.length) {
        deleting = true;
        delay = 1600;
    } else if (deleting && c === 0) {
        deleting = false;
        r = (r + 1) % roles.length;
        delay = 350;
    }
    setTimeout(type, delay);
})();

// ===== Contact form: sends the message to the Django API (/api/contact/) =====
var form = document.getElementById("form");
var statusEl = document.getElementById("status");
form.addEventListener("submit", function (e) {
    e.preventDefault();
    var data = {
        name: form.name.value.trim(),
        email: form.email.value.trim(),
        message: form.message.value.trim(),
    };
    if (!data.name || !/^\S+@\S+\.\S+$/.test(data.email) || !data.message) {
        statusEl.className = "error";
        statusEl.textContent =
            "Please enter your name, a valid email and a message.";
        return;
    }
    statusEl.className = "";
    statusEl.textContent = "Sending…";
    fetch("/api/contact/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": form.querySelector("[name=csrfmiddlewaretoken]")
                .value,
        },
        body: JSON.stringify(data),
    })
        .then(function (res) {
            return res.json().then(function (body) {
                return { ok: res.ok, body: body };
            });
        })
        .then(function (r) {
            statusEl.className = r.ok ? "" : "error";
            statusEl.textContent =
                r.body.message ||
                (r.ok ? "Message sent." : "Something went wrong.");
            if (r.ok) form.reset();
        })
        .catch(function () {
            statusEl.className = "error";
            statusEl.textContent =
                "Could not reach the server. Please try again later or email me directly.";
        });
});

// ===== Scroll progress bar and back-to-top button =====
var progress = document.getElementById("progress");
var topBtn = document.getElementById("top");
window.addEventListener("scroll", function () {
    var h = document.documentElement;
    progress.style.width =
        (h.scrollTop / (h.scrollHeight - h.clientHeight)) * 100 + "%";
    topBtn.classList.toggle("show", h.scrollTop > 600);
});
