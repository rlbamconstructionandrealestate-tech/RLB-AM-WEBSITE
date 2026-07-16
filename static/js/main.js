/*
=========================================================
RLB-AM Construction & Real Estate Ltd.
Main JavaScript
=========================================================
*/

document.addEventListener("DOMContentLoaded", function () {

    /*==========================================
    NAVBAR SCROLL
    ==========================================*/

    const navbar = document.querySelector(".navbar");

    function navbarScroll() {

        if (!navbar) return;

        if (window.scrollY > 60) {

            navbar.classList.add("shadow");

        } else {

            navbar.classList.remove("shadow");

        }

    }

    navbarScroll();

    window.addEventListener("scroll", navbarScroll);



    /*==========================================
    SMOOTH SCROLL
    ==========================================*/

    document.querySelectorAll('a[href^="#"]').forEach(anchor => {

        anchor.addEventListener("click", function (e) {

            const target = document.querySelector(this.getAttribute("href"));

            if (!target) return;

            e.preventDefault();

            target.scrollIntoView({

                behavior: "smooth",

                block: "start"

            });

        });

    });



    /*==========================================
    COUNTER ANIMATION
    ==========================================*/

    const counters = document.querySelectorAll(".counter");

    const counterObserver = new IntersectionObserver(entries => {

        entries.forEach(entry => {

            if (entry.isIntersecting) {

                const counter = entry.target;

                const target = Number(counter.dataset.target);

                let current = 0;

                const increment = Math.max(1, Math.ceil(target / 100));

                function update() {

                    current += increment;

                    if (current >= target) {

                        counter.innerText = target + "+";

                    } else {

                        counter.innerText = current;

                        requestAnimationFrame(update);

                    }

                }

                update();

                counterObserver.unobserve(counter);

            }

        });

    }, {

        threshold: 0.5

    });

    counters.forEach(counter => counterObserver.observe(counter));



    /*==========================================
    FADE-UP ANIMATION
    ==========================================*/

    const animated = document.querySelectorAll(".fade-up");

    const fadeObserver = new IntersectionObserver(entries => {

        entries.forEach(entry => {

            if (entry.isIntersecting) {

                entry.target.classList.add("show");

            }

        });

    }, {

        threshold: .15

    });

    animated.forEach(item => fadeObserver.observe(item));



    /*==========================================
    BACK TO TOP
    ==========================================*/

    const backToTop = document.getElementById("backToTop");

    if (backToTop) {

        window.addEventListener("scroll", () => {

            if (window.scrollY > 400) {

                backToTop.style.display = "flex";

            } else {

                backToTop.style.display = "none";

            }

        });

        backToTop.addEventListener("click", () => {

            window.scrollTo({

                top: 0,

                behavior: "smooth"

            });

        });

    }



    /*==========================================
    LOADER
    ==========================================*/

    const loader = document.getElementById("loader");

    if (loader) {

        window.addEventListener("load", () => {

            loader.style.opacity = "0";

            setTimeout(() => {

                loader.style.display = "none";

            }, 400);

        });

    }



    /*==========================================
    IMAGE HOVER
    ==========================================*/

    document.querySelectorAll(".zoom img").forEach(img => {

        img.addEventListener("mouseenter", function () {

            this.style.transform = "scale(1.08)";

        });

        img.addEventListener("mouseleave", function () {

            this.style.transform = "scale(1)";

        });

    });



    /*==========================================
    ACTIVE NAVIGATION
    ==========================================*/

    const sections = document.querySelectorAll("section[id]");

    window.addEventListener("scroll", () => {

        let current = "";

        sections.forEach(section => {

            const top = section.offsetTop - 120;

            const height = section.offsetHeight;

            if (window.scrollY >= top && window.scrollY < top + height) {

                current = section.getAttribute("id");

            }

        });

        document.querySelectorAll(".navbar .nav-link").forEach(link => {

            link.classList.remove("active");

            if (link.getAttribute("href") === "#" + current) {

                link.classList.add("active");

            }

        });

    });



    /*==========================================
    BUTTON RIPPLE
    ==========================================*/

    document.querySelectorAll(".btn").forEach(btn => {

        btn.addEventListener("click", function (e) {

            const ripple = document.createElement("span");

            ripple.className = "ripple";

            const rect = this.getBoundingClientRect();

            ripple.style.left = (e.clientX - rect.left) + "px";

            ripple.style.top = (e.clientY - rect.top) + "px";

            this.appendChild(ripple);

            setTimeout(() => ripple.remove(), 600);

        });

    });



    /*==========================================
    SCROLL REVEAL
    ==========================================*/

    const revealItems = document.querySelectorAll(

        ".card,.highlight-card,.service-card,.equipment-card,.project-card,.testimonial-card"

    );

    const revealObserver = new IntersectionObserver(entries => {

        entries.forEach(entry => {

            if (entry.isIntersecting) {

                entry.target.animate([

                    {

                        opacity: 0,

                        transform: "translateY(40px)"

                    },

                    {

                        opacity: 1,

                        transform: "translateY(0)"

                    }

                ], {

                    duration: 700,

                    easing: "ease-out",

                    fill: "forwards"

                });

                revealObserver.unobserve(entry.target);

            }

        });

    }, {

        threshold: .15

    });

    revealItems.forEach(item => revealObserver.observe(item));

});