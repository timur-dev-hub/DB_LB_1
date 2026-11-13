
async function loadClients() {
    const response = await fetch("http://localhost:8000/api/clients");

    if (!response.ok) {
        throw new Error(`HTTP error: ${response.status}`);
    }

    const clients = await response.json();
    const tbody = document.getElementById("clients-table");

    tbody.innerHTML = "";

    clients.forEach(client => {
        const row = document.createElement("tr");
        const date = new Date(client.created_at);

        const formatted = date.toLocaleString("uk-UA", {
            day: "2-digit",
            month: "2-digit",
            year: "numeric",
            hour: "2-digit",
            minute: "2-digit"
        });

        const values = [
            client.id,
            client.name,
            client.surname,
            client.phone,
            client.email || "—",
            client.date_of_birth,
            formatted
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
    const response = await fetch("http://localhost:8000/api/clients", {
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
        data.email = data.email?.trim() || null;

        await CreateClient(data);

        modal.close();
        form.reset();

        await loadClients();

    } catch (error) {
        console.error("Ошибка создания клиента:", error);
        alert("Не удалось добавить клиента");
    }
});



loadClients().catch(console.error);
