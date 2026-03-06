// -------- CART COUNT HANDLER --------
function getCartCount() {
    return parseInt(localStorage.getItem("cartCount")) || 0;
}
function setCartCount(count) {
    localStorage.setItem("cartCount", count);
    updateCartBadge();
}
function updateCartBadge() {
    const badge = document.getElementById("cart-count");
    if (badge) {
        badge.textContent = getCartCount();
        badge.style.display = getCartCount() > 0 ? "inline-block" : "none";
    }
}
function showCartMessage() {
    const msg = document.createElement("div");
    msg.textContent = "✅ Item added to cart!";
    msg.style = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: #6d4c41;
        color: white;
        padding: 12px 20px;
        border-radius: 8px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.2);
        z-index: 9999;
        font-weight: bold;
    `;
    document.body.appendChild(msg);
    setTimeout(() => msg.remove(), 2000); // message disappears after 2 seconds
}

document.addEventListener("DOMContentLoaded", () => {

    // ✅ RESET AFTER CHECKOUT
    const params = new URLSearchParams(window.location.search);
    if (params.get("reset") === "1") {
        localStorage.setItem("cartCount", "0");
    }

    updateCartBadge();

    // ✅ ADD TO CART HANDLER
    document.querySelectorAll("form[action='/add_to_cart']").forEach(form => {
        form.addEventListener("submit", (e) => {
            e.preventDefault(); // stop normal submission

            let qtyInput = form.querySelector("input[name='quantity']");
            let qty = qtyInput ? parseInt(qtyInput.value) : 1;

            setCartCount(getCartCount() + qty); // update cart badge
            showCartMessage(); // show "Item added" message

            // submit the form after a short delay so message appears
            setTimeout(() => form.submit(), 100);
        });
    });
});
