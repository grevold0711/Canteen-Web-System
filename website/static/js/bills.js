const ordersData = [
    {id: 'ORD-001', student: 'Juan D.', items: 'Burger, Fries', total: 98, status: 'Completed'},
    {id: 'ORD-002', student: 'Maria L.', items: 'Pizza', total: 75, status: 'Completed'},
    {id: 'ORD-003', student: 'Ana P.', items: 'Milk Tea', total: 50, status: 'Canceled'}
];
 
function generateReport() {
    let orders = 0;
    let revenue = 0;
    let canceled = 0;
    let profit = 0;
    let table = document.getElementById('reportTable');
    table.innerHTML = '';
 
    ordersData.forEach(order => {
        let row = `<tr>
            <td>${order.id}</td>
            <td>${order.student}</td>
            <td>${order.items}</td>
            <td>₱${order.total}</td>
            <td>${order.status}</td>
        </tr>`;
        table.innerHTML += row;
 
        orders++;
        if(order.status === 'Completed') {
            revenue += order.total;
            profit += order.total * 0.9; // example 10% fee
        } else {
            canceled++;
        }
    });
 
    document.getElementById('orders').innerText = orders;
    document.getElementById('revenue').innerText = '₱' + revenue;
    document.getElementById('canceled').innerText = canceled;
    document.getElementById('profit').innerText = '₱' + profit.toFixed(2);
}