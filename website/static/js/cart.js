
let selectedPayment = 'Cash';
function selectPayment(method){ selectedPayment = method; alert('Selected: ' + method); }
function placeOrder(){
     alert('Order placed successfully!\nPayment Method: ' + selectedPayment);
      window.location.href = '/checkout';
}