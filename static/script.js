
const generateBtn = document.getElementById("generateBtn");
const quoteElement = document.getElementById("quote");
const authorElement = document.getElementById("author");
const historyElement = document.getElementById("history");

// Generate random quote
generateBtn.addEventListener("click", async function () {

    generateBtn.disabled = true;
    quoteElement.innerText = "Loading...";
    authorElement.innerText = "";

    try {
        const response = await fetch("/api/quote");

        if (!response.ok) {
            throw new Error("Failed to fetch quote");
        }

        const data = await response.json();

        quoteElement.innerText = `"${data.quote}"`;
        authorElement.innerText = `- ${data.author}`;

        loadHistory();

    } catch (error) {
        quoteElement.innerText = "Unable to load quote. Try again!";
        console.error(error);
    } finally {
        generateBtn.disabled = false;
    }

});

// Load saved quote history
async function loadHistory() {

    try {
        const response = await fetch("/api/history");
        const quotes = await response.json();

        historyElement.innerHTML = "";

        if (quotes.length === 0) {
            historyElement.innerText = "No quotes saved yet.";
            return;
        }

        quotes.forEach(function (item) {

            const card = document.createElement("div");
            card.className = "history-card";

            const quote = document.createElement("p");
            quote.textContent = `"${item.quote}"`;

            const author = document.createElement("small");
            author.textContent = `- ${item.author}`;

            card.appendChild(quote);
            card.appendChild(author);

            historyElement.appendChild(card);

        });

    } catch (error) {
        historyElement.innerText = "Unable to load history.";
        console.error(error);
    }

}

// Load history when page opens
loadHistory();
