document.querySelector('#dec').addEventListener('click', adjustqty);
document.querySelector('#inc').addEventListener('click', adjustqty);

function adjustqty(event) {

    let qty_box;
    qty_box= document.querySelector('#qty');
    if (event.target.innerText == '-') {
        qty_box.value = parseInt(qty_box.value) - 1;
    }

    if (event.target.innerText == '+') {
        qty_box.value = parseInt(qty_box.value) + 1;
    }
    event.preventDefault();
}