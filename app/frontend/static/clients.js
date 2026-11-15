
async function loadClients() {
    const response = await fetch("http://localhost:8000/api/clients");

    if (!response.ok) {
        const errorMessages = {
            422: "Некоректні дані",
            404: "Запитувані дані не знайдено",
            500: "Помилка на стороні сервера"
        };
        if (errorMessages[response.status]) {
            alert(errorMessages[response.status]);
        }
        const error = new Error(`HTTP error: ${response.status}`);
        error.status = response.status;
        throw error;
    }

    const clients = await response.json();
    const tableBody = document.getElementById("clients-table");

    tableBody.innerHTML = "";

    clients.forEach(client => {
        const row = document.createElement("tr");
        const createdAt = new Date(client.created_at);

        const formattedCreatedAt = createdAt.toLocaleString("uk-UA", {
            day: "2-digit",
            month: "2-digit",
            year: "numeric",
            hour: "2-digit",
            minute: "2-digit"
        });

        const rowValues = [
            client.id,
            client.name,
            client.surname,
            client.phone,
            client.email || "—",
            client.date_of_birth,
            formattedCreatedAt
        ];

        rowValues.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value ?? "";
            row.appendChild(cell);
        });

        tableBody.appendChild(row);
    });
}


const clientModal = document.getElementById("client-modal");
const addClientButton = document.getElementById("add-client");
const closeClientButton = document.getElementById("close-modal");

addClientButton.addEventListener("click", () => {
    clientModal.showModal();
});

closeClientButton.addEventListener("click", () => {
    clientModal.close();
});



const clientForm = document.getElementById("client-form");


async function createClient(clientData) {
    const response = await fetch("http://localhost:8000/api/clients", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(clientData)
    });

    if (!response.ok) {
        const errorMessages = {
            422: "Некоректні дані",
            404: "Запитувані дані не знайдено",
            500: "Помилка на стороні сервера"
        };
        if (errorMessages[response.status]) {
            alert(errorMessages[response.status]);
        }
        const error = new Error(`HTTP error: ${response.status}`);
        error.status = response.status;
        throw error;
    }

    return await response.json();
}

clientForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const formData = new FormData(clientForm);
    const clientData = Object.fromEntries(formData.entries());

    try {
        clientData.email = clientData.email?.trim() || null;

        await createClient(clientData);

        clientModal.close();
        clientForm.reset();

        await loadClients();

    } catch (error) {
        console.error("Ошибка создания клиента:", error);
        if (![422, 404, 500].includes(error.status)) {
            alert("Не удалось добавить клиента");
        }
    }
});



loadClients().catch(console.error);
