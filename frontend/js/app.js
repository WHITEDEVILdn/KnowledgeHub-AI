
// KnowledgeHub AI - Frontend Logic

// 1. Utilities and application state
const $ = id => document.getElementById(id);

let token = sessionStorage.getItem("token");
let busy = false;
let uploading = false;
let toastTimer;
let session = 0;

const welcome = $("welcome-screen").cloneNode(true);

function create(tag, text = "", className = "") {
    const node = document.createElement(tag);
    node.textContent = text;
    node.className = className;
    return node;
}

function toast(message, type = "success") {
    $("toast").textContent = message;
    $("toast").className = type;
    $("toast").hidden = false;

    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => $("toast").hidden = true, 3500);
}

function scrollChat() {
    const chat = $("chat-container");
    chat.scrollTop = chat.scrollHeight;
}

// 2. Reusable API function
async function api(path, method = "GET", body) {
    const currentSession = session;
    const headers = token ? { Authorization: "Bearer " + token } : {};

    if (body && !(body instanceof FormData)) {
        headers["Content-Type"] = "application/json";
        body = JSON.stringify(body);
    }

    const response = await fetch("/api/" + path, {
        method, headers, body
    });

    const data = await response.json().catch(() => ({}));

    if (currentSession !== session) {
        throw new Error("Session changed");
    }

    if (!response.ok) {
        if (response.status === 401 && token) logout();

        throw new Error(typeof data.detail === "string"
            ? data.detail : "Something went wrong. Please try again.");
    }

    return data;
}

async function run(button, task) {
    if (button) button.disabled = true;

    try {
        await task();
    } catch (error) {
        if (error.message !== "Session changed") {
            toast(error.message, "error");
        }
    } finally {
        if (button) button.disabled = false;
    }
}

// 3. Authentication
function showApp() {
    $("auth").hidden = Boolean(token);
    $("app").hidden = !token;
    $("logout").hidden = !token;

    if (token) run(null, loadDocuments);
}

async function authenticate(type) {
    const email = $("email").value.trim();
    const password = $("pw").value;

    if (!email || !password) {
        throw new Error("Enter your email and password.");
    }

    const data = await api(type, "POST", { email, password });

    token = data.token;
    session++;
    sessionStorage.setItem("token", token);

    $("pw").value = "";
    showApp();
    toast("Welcome to KnowledgeHub AI!");
}

function logout() {
    session++;
    token = null;
    sessionStorage.removeItem("token");

    $("docs").replaceChildren();
    $("scope").replaceChildren(new Option("All documents", ""));
    $("file").value = "";
    resetChat();
    showApp();
}

for (const type of ["login", "register"]) {
    $(type).onclick = () => {
        $("login").disabled = $("register").disabled = true;

        run(null, () => authenticate(type)).finally(() => {
            $("login").disabled = $("register").disabled = false;
        });
    };
}

$("logout").onclick = logout;

$("show").onchange = () => {
    $("pw").type = $("show").checked ? "text" : "password";
};

// 4. Document library and statistics
async function loadDocuments() {
    const documents = await api("documents");
    const pages = documents.reduce((sum, doc) => sum + doc.pages, 0);
    const chunks = documents.reduce((sum, doc) => sum + doc.chunks, 0);

    $("stat-documents").textContent = documents.length;
    $("stat-pages").textContent = pages;
    $("stat-chunks").textContent = chunks;
    $("stats").textContent =
        `${documents.length} documents, ${pages} pages, ${chunks} chunks`;

    const selected = $("scope").value;

    $("scope").replaceChildren(
        new Option("All documents", ""),
        ...documents.map(doc => new Option(doc.name, doc.id))
    );

    if (documents.some(doc => String(doc.id) === selected)) {
        $("scope").value = selected;
    }

    $("docs").replaceChildren(...documents.map(documentCard));

    if (!documents.length) {
        $("docs").append(create("small", "No documents uploaded yet."));
    }
}

function documentCard(doc) {
    const card = create("div", "", "document-card");
    const info = create("div", "", "document-info");
    const remove = create("button", "×", "document-delete");

    info.append(
        create("div", doc.name, "document-name"),
        create("div", `${doc.pages} pages · ${doc.chunks} chunks`, "document-meta")
    );

    remove.title = "Delete document";
    remove.setAttribute("aria-label", "Delete " + doc.name);

    remove.onclick = () => {
        if (!confirm(`Delete ${doc.name}?`)) return;

        run(remove, async () => {
            await api("documents/" + doc.id, "DELETE");
            resetChat();
            await loadDocuments();
            toast("Document deleted.");
        });
    };

    card.append(create("span", "PDF", "document-icon"), info, remove);
    return card;
}

// 5. PDF upload and drag-and-drop
async function uploadFiles(files) {
    if (uploading || !token || !files.length) return;

    uploading = true;
    const currentSession = session;
    $("file").disabled = true;
    $("upload-progress").hidden = false;

    try {
        for (const file of files) {
            if (currentSession !== session) break;

            if (!file.name.toLowerCase().endsWith(".pdf")) {
                toast("Only PDF files are supported.", "error");
                continue;
            }

            $("upload-status").textContent = "Processing " + file.name;

            const form = new FormData();
            form.append("file", file);

            try {
                await api("documents", "POST", form);
                toast(file.name + " uploaded successfully.");
            } catch (error) {
                if (currentSession !== session) break;
                toast(error.message, "error");
            }
        }

        if (currentSession === session) await loadDocuments();
    } finally {
        uploading = false;
        $("file").disabled = false;
        $("file").value = "";
        $("upload-progress").hidden = true;
    }
}

$("file").onchange = () => {
    run(null, () => uploadFiles([...$("file").files]));
};

const dropzone = $("dropzone");

dropzone.ondragover = event => {
    event.preventDefault();
    dropzone.classList.add("drag-over");
};

dropzone.ondragleave = () => {
    dropzone.classList.remove("drag-over");
};

dropzone.ondrop = event => {
    event.preventDefault();
    dropzone.classList.remove("drag-over");
    run(null, () => uploadFiles([...event.dataTransfer.files]));
};

// 6. Safe basic Markdown formatting
function inlineFormat(parent, text) {
    const parts = text.split(/(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)/g);

    for (const part of parts) {
        if (part.startsWith("**") && part.endsWith("**")) {
            parent.append(create("strong", part.slice(2, -2)));
        } else if (part.startsWith("*") && part.endsWith("*")) {
            parent.append(create("em", part.slice(1, -1)));
        } else if (part.startsWith("`") && part.endsWith("`")) {
            parent.append(create("code", part.slice(1, -1)));
        } else {
            parent.append(document.createTextNode(part));
        }
    }
}

function renderMarkdown(text) {
    const container = create("div", "", "markdown");
    let list = null;

    for (const line of text.split("\n")) {
        const value = line.trim();

        if (!value) {
            list = null;
            continue;
        }

        const bullet = value.match(/^[-*]\s+(.+)$/);
        const numbered = value.match(/^\d+\.\s+(.+)$/);

        if (bullet || numbered) {
            const tag = bullet ? "ul" : "ol";

            if (!list || list.tagName.toLowerCase() !== tag) {
                list = create(tag);
                container.append(list);
            }

            const item = create("li");
            inlineFormat(item, (bullet || numbered)[1]);
            list.append(item);
        } else {
            list = null;
            const heading = /^#{1,6}\s+/.test(value);
            const node = create(heading ? "h3" : "p");

            inlineFormat(node, value.replace(/^#{1,6}\s+/, ""));
            container.append(node);
        }
    }

    return container;
}

// 7. Source citations
function renderSource(source) {
    const card = create("details", "", "source-card");
    const score = Number(source.score);
    const track = create("div", "", "similarity-track");
    const fill = create("div", "", "similarity-fill");

    fill.style.width = `${Math.max(0, Math.min(1, score || 0)) * 100}%`;
    track.append(fill);

    card.append(
        create("summary", `[${source.n}] ${source.document} · Page ${source.page}`),
        create("p", `Similarity score: ${Number.isFinite(score) ? score.toFixed(3) : "N/A"}`, "source-meta"),
        track,
        create("p", source.text, "source-excerpt")
    );

    return card;
}

// 8. Conversation messages
function addMessage(role, text, sources = []) {
    $("welcome-screen")?.remove();

    const message = create("div", "", `message ${role}`);
    const bubble = create("div", "", "message-bubble");

    if (role === "user") {
        bubble.textContent = text;
    } else {
        bubble.append(
            create("div", "✦ KnowledgeHub AI", "message-header"),
            renderMarkdown(text)
        );

        const actions = create("div", "", "message-actions");
        const copy = create("button", "Copy answer");

        copy.onclick = () => run(copy, async () => {
            await navigator.clipboard.writeText(text);
            toast("Answer copied.");
        });

        actions.append(copy);
        bubble.append(actions);

        if (sources.length) {
            bubble.append(create("h3", "Source passages"));
            sources.forEach(source => bubble.append(renderSource(source)));
        }
    }

    message.append(bubble);
    $("out").append(message);
    scrollChat();
}

function resetChat() {
    $("out").replaceChildren(welcome.cloneNode(true));
    $("q").value = "";
    $("loading-indicator").hidden = true;
}

$("new-chat").onclick = () => {
    if (busy) return toast("Please wait for the current answer.", "error");
    resetChat();
    $("q").focus();
};

// 9. AI questions and semantic search
async function query(path) {
    if (busy || !token) return;

    const question = $("q").value.trim();

    if (!question) {
        return toast("Please enter a question.", "error");
    }

    busy = true;
    const currentSession = session;

    $("ask").disabled = $("find").disabled = true;
    $("loading-indicator").hidden = false;

    addMessage("user", question);
    $("q").value = "";
    scrollChat();

    try {
        const result = await api(path, "POST", {
            question,
            document_id: Number($("scope").value) || null
        });

        if (path === "ask") {
            addMessage("assistant", result.answer, result.sources || []);
        } else {
            const sources = result.results || [];
            const text = sources.length
                ? `Found ${sources.length} relevant passages in ${result.ms} ms.`
                : "No relevant passages found. Try uploading a PDF.";

            addMessage("assistant", text, sources);
        }
    } catch (error) {
        if (currentSession === session) {
            addMessage("assistant", "Unable to complete the request. " + error.message);
            $("q").value = question;
            toast(error.message, "error");
        }
    } finally {
        busy = false;
        $("ask").disabled = $("find").disabled = false;
        $("loading-indicator").hidden = true;
        scrollChat();
    }
}

$("ask").onclick = () => query("ask");
$("find").onclick = () => query("search");

$("q").onkeydown = event => {
    if (event.key === "Enter" && !event.shiftKey && !event.isComposing) {
        event.preventDefault();
        query("ask");
    }
};

$("out").onclick = event => {
    const button = event.target.closest("[data-question]");

    if (button) {
        $("q").value = button.dataset.question;
        $("q").focus();
    }
};

// 10. Theme management
function setTheme(theme) {
    document.documentElement.dataset.theme = theme;
    localStorage.setItem("theme", theme);
    $("theme").textContent = theme === "dark" ? "☀" : "☾";
}

$("theme").onclick = () => {
    const current = document.documentElement.dataset.theme;
    setTheme(current === "dark" ? "light" : "dark");
};

// Initialize application
setTheme(localStorage.getItem("theme") || "dark");
showApp();
