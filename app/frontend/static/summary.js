async function loadSummary() {
    const response = await fetch("/api/clients-summary");
    const clientSummaries = await response.json();

    const tableBody = document.getElementById("summary-table");
    tableBody.innerHTML = "";

    clientSummaries.forEach(summaryItem => {
        const client = summaryItem.client;
        const subscription = summaryItem.subscription;

        const row = document.createElement("tr");

        const rowValues = [
            `${client.name} ${client.surname}`,
            client.phone,
            client.email || "—",
            `№ ${subscription.id}`,
            subscription.start_date,
            subscription.end_date,
            subscription.purchase_price
        ];

        rowValues.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        tableBody.appendChild(row);
    });
}

loadSummary();