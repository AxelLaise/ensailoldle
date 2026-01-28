const API_URL = "";

let champions = [];
let guessed = [];
let found = false;

// Récupère tous les champions au chargement
fetch("/champions")
    .then(res => res.json())
    .then(data => {
        champions = data.sort();
        updateDatalist();
    });

// Met à jour le datalist avec le filtre
function updateDatalist(filter = "") {
    const datalist = document.getElementById("champions-list");
    datalist.innerHTML = "";

    champions
        .filter(name => !guessed.includes(name) && name.toLowerCase().startsWith(filter.toLowerCase()))
        .forEach(name => {
            const option = document.createElement("option");
            option.value = name;
            datalist.appendChild(option);
        });
}

// Écoute dynamique sur l'input
const inputField = document.getElementById("champion-input");
inputField.addEventListener("input", (e) => {
    const val = e.target.value;

    // Ne met à jour la datalist que si ce n'est pas un champion déjà deviné
    if (!guessed.includes(val)) {
        updateDatalist(val);
    }
    validateInput();
});

// Fonction pour faire une guess
function makeGuess() {
    if (found) return;

    const input = document.getElementById("champion-input");
    const name = input.value.trim();
    if (!name) return;

    fetch(`${API_URL}/guess/${name}`, { method: "POST" })
        .then(res => {
            if (!res.ok) throw new Error("Champion inconnu");
            return res.json();
        })
        .then(data => {
            guessed = data.guessed; // met à jour les devinés
            displayResult(data.result);
            updateDatalist(input.value); // rafraîchit le datalist en filtrant par input actuel

            if (data.found) {
                found = true;
                document.getElementById("champion-input").disabled = true;
                document.getElementById("submit-btn").disabled = true;
                document.getElementById("message").innerText = `🏆 Champion trouvé : ${data.result.name} !`;
            }
        })
        .catch(err => alert(err.message));

    input.value = "";
}

// Affichage des résultats
function displayResult(result) {
    const resultsDiv = document.getElementById("results");
    const row = document.createElement("div");
    row.className = "row";

    addCell(row, result.name, "gray");
    addBoolCell(row, result.gender);
    addColorCell(row, result.region);
    addBoolCell(row, result.attack_type);
    addColorCell(row, result.lane);
    addColorCell(row, result.genre);
    addTextCell(row, result.release);
    addTextCell(row, result.skincount);

    resultsDiv.prepend(row);
}

function addCell(row, text, color) {
    const cell = document.createElement("div");
    cell.className = `cell ${color}`;
    cell.innerText = text;
    row.appendChild(cell);
}

function addBoolCell(row, data) {
    const [ok, value] = data;
    addCell(row, value, ok ? "green" : "red");
}

function addColorCell(row, data) {
    const [color, value] = data;
    addCell(row, value.join(", "), color);
}

function addTextCell(row, data) {
    const [state, value] = data;
    const cell = document.createElement("div");
    cell.className = "cell";

    let arrow = "";
    let colorClass = "red";

    if (state === "equal") {
        arrow = "▬";
        colorClass = "green";
    } else if (state === "before") {
        arrow = "▼";
    } else if (state === "after") {
        arrow = "▲";
    }

    cell.innerText = `${value} ${arrow}`;
    cell.classList.add(colorClass);
    row.appendChild(cell);
}

// Validation du bouton "Valider"
function validateInput() {
    const input = document.getElementById("champion-input");
    const button = document.getElementById("submit-btn");

    button.disabled = !champions.includes(input.value) || guessed.includes(input.value) || found;
}

// Nouvelle partie
function newGame() {
    fetch(`${API_URL}/reset`, { method: "POST" })
        .then(res => res.json())
        .then(() => {
            guessed = [];
            found = false;
            document.getElementById("champion-input").disabled = false;
            document.getElementById("submit-btn").disabled = false;
            document.getElementById("message").innerText = "";
            document.getElementById("champion-input").value = "";
            updateDatalist();
            document.getElementById("results").innerHTML = "";
        });
}
