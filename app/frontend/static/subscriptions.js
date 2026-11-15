
async function loadSubscriptions() {
    const response = await fetch("http://localhost:8000/api/subscriptions");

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

    const subscriptions = await response.json();
    const tableBody = document.getElementById("clients-table");

    tableBody.innerHTML = "";

    subscriptions.forEach(subscription => {
        const row = document.createElement("tr");
        const startDate = new Date(subscription.start_date);

        const formattedStartDate = startDate.toLocaleString("uk-UA", {
            day: "2-digit",
            month: "2-digit",
            year: "numeric",
        });


        const endDate = new Date(subscription.end_date);

        const formattedEndDate = endDate.toLocaleString("uk-UA", {
            day: "2-digit",
            month: "2-digit",
            year: "numeric",
        });


        const rowValues = [
            subscription.id,
            subscription.client_id,
            formattedStartDate,
            formattedEndDate,
            subscription.purchase_price
        ];

        rowValues.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value ?? "";
            row.appendChild(cell);
        });

        tableBody.appendChild(row);
    });
}


const subscriptionModal = document.getElementById("client-modal");
const addSubscriptionButton = document.getElementById("add-client");
const closeSubscriptionButton = document.getElementById("close-modal");

addSubscriptionButton.addEventListener("click", () => {
    subscriptionModal.showModal();
});

closeSubscriptionButton.addEventListener("click", () => {
    subscriptionModal.close();
});



const subscriptionForm = document.getElementById("client-form");


async function createSubscription(subscriptionData) {
    const response = await fetch("http://localhost:8000/api/subscriptions", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(subscriptionData)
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

subscriptionForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const formData = new FormData(subscriptionForm);
    const subscriptionData = Object.fromEntries(formData.entries());
    try {
        await createSubscription(subscriptionData);

        subscriptionModal.close();
        subscriptionForm.reset();

        await loadSubscriptions();

    } catch (error) {
        if (![422, 404, 500].includes(error.status)) {
            alert("Клиент не найден");
        }
    }
});



loadSubscriptions().catch(console.error);
