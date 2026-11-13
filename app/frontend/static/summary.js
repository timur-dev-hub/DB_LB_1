async function loadSummary() {
    const response = await fetch("/api/clients-summary");
    const data = await response.json();

    const tbody = document.getElementById("summary-table");
    tbody.innerHTML = "";

    data.forEach(item => {
        const client = item.client;
        const subscription = item.subscription;

        const row = document.createElement("tr");

        const values = [
            `${client.name} ${client.surname}`,
            client.phone,
            client.email || "—",
            `№ ${subscription.id}`,
            subscription.start_date,
            subscription.end_date,
            subscription.purchase_price,
            item.visits_count
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        tbody.appendChild(row);
    });
}

loadSummary();