// Order data (from checkout)
const orderItems = [
  { name: "Burger", price: 49, qty: 1 },
  { name: "Fries", price: 49, qty: 1 }
];

// Receipt details
const receiptNo = "FEU-" + Math.floor(Math.random() * 1000000);
const dateTime = new Date().toLocaleString();
const paymentMethod = localStorage.getItem("paymentMethod") || "Cash";

document.getElementById("receiptNo").textContent = receiptNo;
document.getElementById("dateTime").textContent = dateTime;
document.getElementById("paymentMethod").textContent = paymentMethod;

// Render items
let total = 0;
const itemsList = document.getElementById("itemsList");

orderItems.forEach(item => {
  const subtotal = item.price * item.qty;
  total += subtotal;

  const row = document.createElement("div");
  row.className = "item-row";

  row.innerHTML = `
    <div class="item-left">
      <span>${item.qty}x</span>
      <span>${item.name}</span>
    </div>
    <span>₱${subtotal.toFixed(2)}</span>
  `;

  itemsList.appendChild(row);
});

document.getElementById("totalAmount").textContent = "₱" + total.toFixed(2);

// Save receipt
function acceptReceipt() {
  const receiptData = {
    receiptNo,
    dateTime,
    paymentMethod,
    items: orderItems,
    total
  };

  localStorage.setItem("lastReceipt", JSON.stringify(receiptData));
  alert("Receipt accepted and saved successfully!");
   window.location.href = '/';
}