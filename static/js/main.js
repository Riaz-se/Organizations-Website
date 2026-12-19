document.addEventListener("DOMContentLoaded", function () {
  // Add small client-side enhancements here as the site grows.
  document.querySelectorAll('a[target="_blank"]').forEach(function (link) {
    link.setAttribute("rel", "noopener noreferrer");
  });
});
/* =========================================
   GALLERY SCROLL REVEAL
========================================= */

document.addEventListener("DOMContentLoaded", function () {

    const galleryCards = document.querySelectorAll(
        ".gallery-page .reveal-card"
    );

    if (!galleryCards.length) return;

    if (
        window.matchMedia("(prefers-reduced-motion: reduce)").matches ||
        !("IntersectionObserver" in window)
    ) {
        galleryCards.forEach(card => {
            card.classList.add("is-visible");
        });

        return;
    }

    const observer = new IntersectionObserver(
        function (entries, observer) {

            entries.forEach(entry => {

                if (entry.isIntersecting) {

                    entry.target.classList.add("is-visible");

                    observer.unobserve(entry.target);
                }

            });

        },
        {
            threshold: 0.12
        }
    );

    galleryCards.forEach((card, index) => {

        card.style.transitionDelay = `${(index % 4) * 100}ms`;

        observer.observe(card);

    });

});

/* =========================================================
   HOME HERO IMAGE SLIDER
   HORIZONTAL SLIDE TRANSITION
========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    const hero = document.querySelector(".hero-full");

    if (!hero) return;

    const slides = hero.querySelectorAll(".hero-slide");
    const dots = hero.querySelectorAll(".hero-slider-dot");

    const prevBtn = hero.querySelector(".hero-prev");
    const nextBtn = hero.querySelector(".hero-next");

    if (slides.length <= 1) return;

    let currentIndex = 0;
    let sliderInterval = null;
    let isAnimating = false;

    const SLIDE_DURATION = 6000;
    const TRANSITION_DURATION = 1500;


    /* INITIAL SLIDE */

    slides.forEach(function (slide, index) {

        slide.classList.remove(
            "active",
            "previous",
            "exit-to-left",
            "exit-to-right",
            "enter-from-left"
        );

        if (index === 0) {
            slide.classList.add("active");
        }

    });


    /* UPDATE DOTS */

    function updateDots(index) {

        dots.forEach(function (dot, i) {

            dot.classList.toggle("active", i === index);

        });

    }


    /* SHOW SLIDE */

    function showSlide(index, direction = "next") {

        if (isAnimating) return;

        index = (index + slides.length) % slides.length;

        if (index === currentIndex) return;

        isAnimating = true;

        const oldSlide = slides[currentIndex];
        const newSlide = slides[index];

        // Prepare incoming slide
        newSlide.classList.remove(
            "exit-to-left",
            "exit-to-right",
            "enter-from-left"
        );

        if (direction === "previous") {

            newSlide.classList.add("enter-from-left");

        }

        // Apply initial position before animation
        void newSlide.offsetWidth;

        // Move old slide out
        oldSlide.classList.remove("active");

        if (direction === "next") {

            oldSlide.classList.add("exit-to-left");

        } else {

            oldSlide.classList.add("exit-to-right");

        }

        // Move new slide in
        newSlide.classList.add("active");

        newSlide.classList.remove("enter-from-left");

        currentIndex = index;

        updateDots(currentIndex);

        // Clean up after transition
        setTimeout(function () {

            oldSlide.classList.remove(
                "exit-to-left",
                "exit-to-right",
                "previous"
            );

            isAnimating = false;

        }, TRANSITION_DURATION + 100);

    }


    /* NEXT SLIDE */

    function nextSlide() {

        showSlide(currentIndex + 1, "next");

    }


    /* PREVIOUS SLIDE */

    function previousSlide() {

        showSlide(currentIndex - 1, "previous");

    }


    /* STOP SLIDER */

    function stopSlider() {

        if (sliderInterval !== null) {

            clearInterval(sliderInterval);

            sliderInterval = null;

        }

    }


    /* START SLIDER */

    function startSlider() {

        stopSlider();

        sliderInterval = setInterval(function () {

            nextSlide();

        }, SLIDE_DURATION);

    }


    /* NEXT BUTTON */

    if (nextBtn) {

        nextBtn.addEventListener("click", function () {

            if (isAnimating) return;

            nextSlide();

            startSlider();

        });

    }


    /* PREVIOUS BUTTON */

    if (prevBtn) {

        prevBtn.addEventListener("click", function () {

            if (isAnimating) return;

            previousSlide();

            startSlider();

        });

    }


    /* DOT NAVIGATION */

    dots.forEach(function (dot, index) {

        dot.addEventListener("click", function () {

            if (isAnimating || index === currentIndex) return;

            const direction =
                index > currentIndex ? "next" : "previous";

            showSlide(index, direction);

            startSlider();

        });

    });

    /* PAUSE ON KEYBOARD FOCUS */

    hero.addEventListener("focusin", function () {

        stopSlider();

    });

    hero.addEventListener("focusout", function (event) {

        if (!hero.contains(event.relatedTarget)) {

            startSlider();

        }

    });


    /* START AUTOMATIC SLIDER */

    updateDots(0);

    startSlider();

});