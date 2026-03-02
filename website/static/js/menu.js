
let cart = {};
function addToCart(item, price) {
  if (!cart[item]) {
    cart[item] = { price: price, qty: 1 };
  } else {
    cart[item].qty++;
  }
  console.log("Cart:", cart);
  alert(item + " added to cart!");
}
