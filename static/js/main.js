document.addEventListener('DOMContentLoaded', () => {
    initParticles();
    initGSAP();
    initCartAnimations();
});

function initParticles() {
    const container = document.getElementById('particles-container');
    const particleCount = 50;

    for (let i = 0; i < particleCount; i++) {
        const particle = document.createElement('div');
        particle.classList.add('particle');
        
        // Randomize properties
        const size = Math.random() * 3 + 1;
        const left = Math.random() * 100;
        const top = Math.random() * 100;
        const duration = Math.random() * 10 + 5;
        const delay = Math.random() * 5;

        particle.style.width = `${size}px`;
        particle.style.height = `${size}px`;
        particle.style.left = `${left}vw`;
        particle.style.top = `${top}vh`;
        particle.style.animationDuration = `${duration}s`;
        particle.style.animationDelay = `${delay}s`;

        container.appendChild(particle);
    }
}

function initGSAP() {
    gsap.registerPlugin(ScrollTrigger);

    // Fade in nav
    gsap.from('.glass-nav', {
        y: -50,
        opacity: 0,
        duration: 1,
        ease: 'power3.out'
    });

    // Stagger animate product cards on scroll
    gsap.utils.toArray('.glass-card').forEach((card, i) => {
        gsap.from(card, {
            scrollTrigger: {
                trigger: card,
                start: 'top bottom-=100',
                toggleActions: 'play none none reverse'
            },
            y: 50,
            opacity: 0,
            duration: 0.8,
            ease: 'back.out(1.7)',
            delay: i % 3 * 0.1 // Stagger row items
        });
    });
}

function initCartAnimations() {
    const addToCartBtns = document.querySelectorAll('.add-to-cart-btn');
    const cartIcon = document.querySelector('.cart-link');
    const cartCount = document.querySelector('.cart-count');

    addToCartBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            
            const card = e.target.closest('.glass-card');
            const img = card.querySelector('.product-image');
            
            if (!img) return;

            // Create flying clone
            const clone = img.cloneNode();
            const imgRect = img.getBoundingClientRect();
            const cartRect = cartIcon.getBoundingClientRect();

            clone.classList.add('flying-item');
            clone.style.left = `${imgRect.left}px`;
            clone.style.top = `${imgRect.top}px`;
            document.body.appendChild(clone);

            // GSAP Zero Gravity Path Animation
            gsap.to(clone, {
                x: cartRect.left - imgRect.left + (cartRect.width / 2) - 20,
                y: cartRect.top - imgRect.top + (cartRect.height / 2) - 20,
                scale: 0.2,
                opacity: 0.5,
                duration: 1.2,
                ease: 'power2.inOut',
                onComplete: () => {
                    clone.remove();
                    // Bump cart count
                    gsap.fromTo(cartCount, 
                        { scale: 1.5, backgroundColor: '#fff' }, 
                        { scale: 1, backgroundColor: '#bc13fe', duration: 0.5 }
                    );
                    
                    // Simple AJAX form submission simulation
                    const form = e.target.closest('form');
                    if(form) {
                        fetch(form.action, {
                            method: 'POST',
                            body: new FormData(form),
                            headers: {
                                'X-Requested-With': 'XMLHttpRequest'
                            }
                        }).then(res => res.json()).then(data => {
                            if(data.cart_count !== undefined) {
                                cartCount.innerText = data.cart_count;
                            }
                        });
                    }
                }
            });
        });
    });
}
