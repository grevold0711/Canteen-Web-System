let cart = 0;

function addToCart(item) {
    cart++;
    document.getElementById('cartCount').innerText = cart;
    document.getElementById('cartTooltip').innerText = `${cart} item${cart > 1 ? 's' : ''}`;
}

function showCartTooltip() {
    document.getElementById('cartTooltip').style.display = 'block';
}

function hideCartTooltip() {
    document.getElementById('cartTooltip').style.display = 'none';
}

function openCart() {
    window.location.href = '/cart'; // redirect to your cart page
}
function toggleSidebar() {
    const sidebar = document.querySelector('.sidebar');
    const toggleBtn = document.getElementById('sidebar-toggle');
    
    sidebar.classList.toggle('hidden');

    if (sidebar.classList.contains('hidden')) {
        toggleBtn.style.left = '10px'; // button moves to edge when sidebar hidden
    } else {
        toggleBtn.style.left = '250px'; // button matches sidebar width
    }
}
function searchMenu() {
    const input = document.getElementById('searchInput').value.toLowerCase();
    const cards = document.querySelectorAll('.detail-card');
    cards.forEach(card => {
        const name = card.querySelector('h4').innerText.toLowerCase();
        card.style.display = name.includes(input) ? 'block' : 'none';
    });
}
