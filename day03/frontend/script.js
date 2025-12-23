const API = "http://127.0.0.1:8000";

function search() {
    const q = document.getElementById("search").value;

    fetch(`${API}/products/search?q=${q}`)
        .then(res => res.json())
        .then(data => {
            let html = "";
            data.forEach(p => {
                html += `
                    <div class="product">
                        <h3>${p.name}</h3>
                        <p>Category: ${p.category}</p>
                        <p>Price: ₹${p.price}</p>
                    </div>
                `;
            });
            document.getElementById("products").innerHTML = html;
        });
}
