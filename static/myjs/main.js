document.addEventListener('DOMContentLoaded', () => {
    
    // 1. Buscamos la caja negra grande
    const lightboxBox = document.getElementById("zoomImgBox");

    // Solo ejecutamos si existe la caja (para evitar errores en otras páginas)
    if (lightboxBox) {
        const lightboxImg = document.getElementById("zoomImgDisplay");
        const closeBtn = document.getElementById("closeBtn");
        // Buscamos todas las fotos que tengan la clase js-zoom-trigger
        const thumbnails = document.querySelectorAll(".js-zoom-trigger");

        // --- ABRIR ---
        thumbnails.forEach(thumbnail => {
            thumbnail.addEventListener("click", function() {
                // AQUÍ ESTÁ LA CLAVE:
                // Obtenemos la URL desde el atributo que pusimos en el HTML
                const imgUrl = this.getAttribute("data-img-url");
                
                if (imgUrl) {
                    // Se la asignamos a la imagen grande
                    lightboxImg.setAttribute("src", imgUrl);
                    // Mostramos la caja
                    lightboxBox.classList.add("active");
                } else {
                    console.error("No se encontró la URL de la imagen");
                }
            });
        });

        // --- CERRAR ---
        const closeLightbox = () => {
            lightboxBox.classList.remove("active");
            setTimeout(() => {
                lightboxImg.setAttribute("src", ""); // Limpiar para que no parpadee la próxima vez
            }, 300);
        };

        closeBtn.addEventListener("click", closeLightbox);
        
        // Cerrar al dar click en lo negro (fuera de la foto)
        lightboxBox.addEventListener("click", (e) => {
            if (e.target === lightboxBox) {
                closeLightbox();
            }
        });
    }
});

