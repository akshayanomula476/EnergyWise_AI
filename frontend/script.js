
const API_URL = "https://energywise-ai.onrender.com";

async function analyzeEnergy() {
    const appliance = document.getElementById("appliance").value;
    const unitsText = document.getElementById("units").value;
    const rateText = document.getElementById("rate").value;

    const units = Number(unitsText);
    const rate = Number(rateText);

    const result = document.getElementById("result");

    if (
        unitsText === "" ||
        rateText === "" ||
        !Number.isFinite(units) ||
        !Number.isFinite(rate) ||
        units < 0 ||
        rate < 0
    ) {
        result.textContent = "Please enter valid non-negative numbers.";
        return;
    }

    result.textContent = "Analyzing...";

    try {
        const response = await fetch(`${API_URL}/analyze`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                appliance,
                units,
                rate
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed");
        }

        result.replaceChildren();

        const heading = document.createElement("h3");
        heading.textContent = "Analysis Results";

        const details = document.createElement("p");
        details.textContent =
            `Appliance: ${data.appliance} | Energy: ${data.units} kWh`;

        const bill = document.createElement("h2");
        bill.textContent = `Estimated Bill: ₹${data.bill}`;

        const suggestion = document.createElement("p");
        suggestion.textContent = data.suggestion;

        result.append(heading, details, bill, suggestion);

        await loadRecords();

    } catch (error) {
        result.textContent = error.message ||
            "Backend connection failed.";
    }
}

async function loadRecords() {
    const history = document.getElementById("history");

    try {
        const response = await fetch(`${API_URL}/records`);

        if (!response.ok) {
            throw new Error("History unavailable");
        }

        const records = await response.json();

        history.replaceChildren();

        if (records.length === 0) {
            history.textContent = "No energy records yet.";
            return;
        }

        records.forEach(record => {
            const item = document.createElement("div");
            item.className = "record";

            const title = document.createElement("strong");
            title.textContent = record.appliance;

            const details = document.createElement("p");
            details.textContent =
                `${record.units} kWh | Estimated bill: ₹${record.bill}`;

            item.append(title, details);
            history.appendChild(item);
        });

    } catch (error) {
        history.textContent =
            "Unable to load history. Check backend and database.";
    }
}

loadRecords();
