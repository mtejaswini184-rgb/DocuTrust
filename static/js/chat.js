const form = document.getElementById("chatForm");
const chatBox = document.getElementById("chatBox");
const input = document.getElementById("question");
const button = form.querySelector("button");

// ==============================
// Add Chat Message
// ==============================
function addMessage(message, sender) {

    const div = document.createElement("div");

    div.className = sender === "user"
        ? "user-message"
        : "bot-message";

    div.innerHTML = message;

    chatBox.appendChild(div);

    // Auto-scroll
    chatBox.scrollTop = chatBox.scrollHeight;
}


// ==============================
// Loading Message
// ==============================
function addLoadingMessage() {

    const div = document.createElement("div");

    div.className = "bot-message";

    div.id = "loadingMessage";

    div.innerHTML = "🤖 <em>Thinking...</em>";

    chatBox.appendChild(div);

    chatBox.scrollTop = chatBox.scrollHeight;
}


// ==============================
// Remove Loading Message
// ==============================
function removeLoadingMessage() {

    const loading = document.getElementById("loadingMessage");

    if (loading) {
        loading.remove();
    }

}


// ==============================
// Submit Question
// ==============================
form.addEventListener("submit", async function (e) {

    e.preventDefault();

    const question = input.value.trim();

    if (question === "") return;

    // Display user question
    addMessage(question, "user");

    input.value = "";

    button.disabled = true;

    addLoadingMessage();

    try {

        const response = await fetch("/ask", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })

        });

        const data = await response.json();

        removeLoadingMessage();

        if (data.answer) {

            // Preserve new lines from the AI
            let formattedAnswer = data.answer.replace(/\n/g, "<br>");

            let responseHTML = `
                <div>${formattedAnswer}</div>
            `;

            // Show Sources
            if (data.sources && data.sources.length > 0) {

                responseHTML += `
                    <br>
                    <strong>📚 Sources</strong>
                    <ul>
                `;

                data.sources.forEach(source => {

                    responseHTML += `
                        <li>${source}</li>
                    `;

                });

                responseHTML += `
                    </ul>
                `;
            }

            addMessage(responseHTML, "bot");

        }

        else if (data.error) {

            addMessage(
                `<span style="color:red;">❌ ${data.error}</span>`,
                "bot"
            );

        }

        else {

            addMessage(
                `<span style="color:red;">❌ Unexpected server response.</span>`,
                "bot"
            );

        }

    }

    catch (error) {

        removeLoadingMessage();

        addMessage(
            `<span style="color:red;">❌ Unable to connect to the server.</span>`,
            "bot"
        );

        console.error(error);

    }

    button.disabled = false;

    input.focus();

});


// ==============================
// Press Enter to Send
// ==============================
input.addEventListener("keypress", function (e) {

    if (e.key === "Enter") {

        e.preventDefault();

        form.dispatchEvent(new Event("submit"));

    }

});