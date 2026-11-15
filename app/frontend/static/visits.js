
async function loadVisits() {
    const response = await fetch("http://localhost:8000/api/visits");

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

    const visits = await response.json();
    const tableBody = document.getElementById("clients-table");

    tableBody.innerHTML = "";

    visits.forEach(visit => {

        const row = document.createElement("tr");

        const visitedAt = new Date(visit.visited_at);

        const formattedVisitedAt = visitedAt.toLocaleString("uk-UA", {
            day: "2-digit",
            month: "2-digit",
            year: "numeric",
            hour: "2-digit",
            minute: "2-digit"
        });

        const rowValues = [
            visit.id,
            visit.subscription_id,
            formattedVisitedAt
        ];

        rowValues.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value ?? "";
            row.appendChild(cell);
        });

        tableBody.appendChild(row);
    });
}


const visitModal = document.getElementById("client-modal");
const addVisitButton = document.getElementById("add-client");
const closeVisitButton = document.getElementById("close-modal");

addVisitButton.addEventListener("click", () => {
    visitModal.showModal();
});

closeVisitButton.addEventListener("click", () => {
    visitModal.close();
});



const visitForm = document.getElementById("client-form");


async function createVisit(visitData) {
    const response = await fetch("http://localhost:8000/api/visits", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(visitData)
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

visitForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const formData = new FormData(visitForm);
    const visitData = Object.fromEntries(formData.entries());
    try {
        await createVisit(visitData);

        visitModal.close();
        visitForm.reset();

        await loadVisits();

    } catch (error) {
        if (![422, 404, 500].includes(error.status)) {
            alert("Абонимент не найден");
        }
    }
});



loadVisits().catch(console.error);
