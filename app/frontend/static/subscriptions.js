
async function loadClients() {
    const response = await fetch("http://localhost:8000/api/subscriptions");

    if (!response.ok) {
        throw new Error(`HTTP error: ${response.status}`);
    }

    const clients = await response.json();
    const tbody = document.getElementById("clients-table");

    tbody.innerHTML = "";

    clients.forEach(client => {
        const row = document.createElement("tr");
        const start_date = new Date(client.start_date);

        const start_date_formatted = start_date.toLocaleString("uk-UA", {
            day: "2-digit",
            month: "2-digit",
            year: "numeric",
        });


        const end_date = new Date(client.end_date);

        const end_date_formatted = end_date.toLocaleString("uk-UA", {
            day: "2-digit",
            month: "2-digit",
            year: "numeric",
        });


        const values = [
            client.id,
            client.client_id,
            start_date_formatted,
            end_date_formatted,
            client.purchase_price
        ];

        values.forEach(value => {
            const td = document.createElement("td");
            td.textContent = value ?? "";
            row.appendChild(td);
        });

        tbody.appendChild(row);
    });
}


const modal = document.getElementById("client-modal");
const addButton = document.getElementById("add-client");
const closeButton = document.getElementById("close-modal");

addButton.addEventListener("click", () => {
    modal.showModal();
});

closeButton.addEventListener("click", () => {
    modal.close();
});



const form = document.getElementById("client-form");


async function CreateClient(data) {
    const response = await fetch("http://localhost:8000/api/subscriptions", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    if (!response.ok) {
        throw new Error(`HTTP error: ${response.status}`);
    }

    return await response.json();
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());
    try {
        await CreateClient(data);

        modal.close();
        form.reset();

        await loadClients();

    } catch (error) {
        alert("Клиент не найден");
    }
});



loadClients().catch(console.error);
