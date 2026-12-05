
const input = document.getElementById("transcriptInput");
const message = document.getElementById("message");
const results = document.getElementById("results");

async function runAudit() {

    const button = document.getElementById("auditButton");

    let payload;

    try {
        payload = JSON.parse(input.value);
    } catch (error) {
        message.textContent = "Invalid JSON. Please check your input.";
        return;
    }

    button.disabled = true;
    message.textContent = "Analysing transcript...";

    try {

        const response = await fetch("/audit", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Audit request failed."
            );
        }

        displayResults(data);

        message.textContent = "Audit completed successfully.";

        await loadHistory();

    } catch (error) {

        message.textContent = error.message;

    } finally {

        button.disabled = false;

    }
}


function displayResults(data) {

    results.classList.remove("hidden");

    document.getElementById("auditStatus").textContent =
        data.status;

    document.getElementById("violationCount").textContent =
        data.violation_count;

    document.getElementById("turnCount").textContent =
        data.total_turns;

    document.getElementById("auditId").textContent =
        "Audit ID: " + data.audit_id;

    const list = document.getElementById("violationList");

    list.replaceChildren();

    if (data.violations.length === 0) {

        const safeMessage = document.createElement("p");

        safeMessage.textContent =
            "No configured policy phrases were detected.";

        safeMessage.className = "muted";

        list.appendChild(safeMessage);

        return;
    }

    data.violations.forEach(violation => {

        const card = document.createElement("div");

        card.className = "violation";

        const title = document.createElement("h4");
        title.textContent =
            violation.rule_id + " - " + violation.rule_name;

        const severity = document.createElement("p");
        severity.className = "severity";
        severity.textContent =
            "SEVERITY: " + violation.severity.toUpperCase();

        const description = document.createElement("p");
        description.textContent = violation.description;

        card.append(title, severity, description);

        violation.evidence.forEach(item => {

            const evidence = document.createElement("div");
            evidence.className = "evidence";

            const turn = document.createElement("p");
            turn.textContent =
                "Turn: " + item.turn_id +
                " | Speaker: " + item.speaker;

            const matched = document.createElement("p");
            matched.textContent =
                "Matched phrase: " + item.matched_term;

            const quote = document.createElement("p");
            quote.textContent =
                "Original text: " + item.original_text;

            evidence.append(turn, matched, quote);

            card.appendChild(evidence);

        });

        list.appendChild(card);

    });
}


async function loadHistory() {

    const history = document.getElementById("historyList");

    history.textContent = "Loading audit history...";

    try {

        const response = await fetch("/audits");

        const data = await response.json();

        if (!response.ok) {
            throw new Error("Unable to load audit history.");
        }

        history.replaceChildren();

        if (data.audits.length === 0) {

            history.textContent = "No audits available.";

            return;
        }

        data.audits.forEach(audit => {

            const item = document.createElement("div");

            item.className = "history-item";

            const title = document.createElement("strong");
            title.textContent =
                audit.transcript_id + " - " + audit.status;

            const details = document.createElement("small");
            details.textContent =
                "Violations: " + audit.violation_count +
                " | Policy: " + audit.policy_version;

            const id = document.createElement("small");
            id.textContent = "Audit ID: " + audit.audit_id;

            item.append(title, details, id);

            history.appendChild(item);

        });

    } catch (error) {

        history.textContent = error.message;

    }
}
