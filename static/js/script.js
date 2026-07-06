/*=========================================
  SignSecure - Main JavaScript
=========================================*/

document.addEventListener("DOMContentLoaded", function () {


    /*==============================
      AOS Animation
    ==============================*/

    if (typeof AOS !== "undefined") {
        AOS.init({
            duration: 1000,
            once: true,
            offset: 100,
            easing: "ease-in-out"
        });
    }

    /*==============================
      Sticky Navbar
    ==============================*/

    const navbar = document.querySelector(".custom-navbar");

    window.addEventListener("scroll", function () {

        if (navbar) {

            if (window.scrollY > 50) {
                navbar.classList.add("sticky");
            } else {
                navbar.classList.remove("sticky");
            }

        }

    });

    /*==============================
      Smooth Scroll
    ==============================*/

    document.querySelectorAll('a[href^="#"]').forEach(anchor => {

        anchor.addEventListener("click", function (e) {

            const target = document.querySelector(this.getAttribute("href"));

            if (target) {

                e.preventDefault();

                target.scrollIntoView({

                    behavior: "smooth"

                });

            }

        });

    });
});
    /*=========================================
      Image Preview (Save Signature & Verify)
    =========================================*/

    const fileInputs = document.querySelectorAll('input[type="file"]');

    fileInputs.forEach(input => {

        input.addEventListener("change", function () {

            const file = this.files[0];

            if (!file) return;

            const reader = new FileReader();

            reader.onload = function (e) {

                const preview = input.parentElement.querySelector(".image-preview");

                if (preview) {

                    preview.innerHTML = `
                        <img src="${e.target.result}"
                             class="img-fluid rounded"
                             style="max-height:220px;">
                    `;

                }

            }

            reader.readAsDataURL(file);

        });

    });


    /*=========================================
      Animated Counter
    =========================================*/

    const counters = document.querySelectorAll(".counter");

    counters.forEach(counter => {

        counter.innerText = "0";

        const updateCounter = () => {

            const target = +counter.getAttribute("data-target");

            const count = +counter.innerText;

            const increment = target / 120;

            if (count < target) {

                counter.innerText = `${Math.ceil(count + increment)}`;

                setTimeout(updateCounter, 20);

            } else {

                counter.innerText = target;

            }

        }

        updateCounter();

    });


    /*=========================================
      Card Hover Animation
    =========================================*/

    document.querySelectorAll(".feature-card,.service-card,.info-box,.work-card,.security-card")
        .forEach(card => {

            card.addEventListener("mouseenter", () => {

                card.style.transform = "translateY(-10px)";

            });

            card.addEventListener("mouseleave", () => {

                card.style.transform = "translateY(0px)";

            });

        });


    /*=========================================
      Button Ripple Effect
    =========================================*/

    document.querySelectorAll(".btn,.contact-btn,.verify-btn,.register-login-btn")
        .forEach(button => {

            button.addEventListener("click", function (e) {

                let ripple = document.createElement("span");

                ripple.classList.add("ripple");

                this.appendChild(ripple);

                let x = e.clientX - e.target.offsetLeft;

                let y = e.clientY - e.target.offsetTop;

                ripple.style.left = `${x}px`;

                ripple.style.top = `${y}px`;

                setTimeout(() => {

                    ripple.remove();

                }, 600);

            });

        });
    /*=========================================
      Contact Form Validation
    =========================================*/

    const forms = document.querySelectorAll("form");

    forms.forEach(form => {

        form.addEventListener("submit", function (e) {

            let valid = true;

            this.querySelectorAll("input[required],textarea[required]")
                .forEach(input => {

                    if (input.value.trim() === "") {

                        input.style.border = "2px solid red";

                        valid = false;

                    } else {

                        input.style.border = "1px solid #ced4da";

                    }

                });

            if (!valid) {

                e.preventDefault();

                alert("Please fill all required fields.");

            }

        });

    });


    /*=========================================
      Scroll Reveal
    =========================================*/

    const revealElements = document.querySelectorAll(".reveal");

    window.addEventListener("scroll", () => {

        revealElements.forEach(el => {

            const windowHeight = window.innerHeight;

            const top = el.getBoundingClientRect().top;

            if (top < windowHeight - 100) {

                el.classList.add("active");

            }

        });

    });


    /*=========================================
      Current Year
    =========================================*/

    const year = document.getElementById("year");

    if (year) {

        year.innerHTML = new Date().getFullYear();

    }
 // DOMContentLoaded End
