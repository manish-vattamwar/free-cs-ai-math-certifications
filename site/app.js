const data = window.CATALOG.credentials;

const groups = [
  {
    name: "Domain",
    key: "domain",
    options: [
      ["computer-science", "Computer science"],
      ["artificial-intelligence", "AI"],
      ["mathematics", "Math"],
    ],
  },
  {
    name: "Cost",
    key: "cost",
    options: [
      ["free", "Free to earn"],
      ["free-learning-paid-exam", "Free training, paid exam"],
      ["free-content-paid-certificate", "Free content, paid certificate"],
      ["subscription", "Subscription"],
    ],
  },
  {
    name: "Exam",
    key: "label",
    options: [
      ["free-exam", "Free exam"],
      ["paid-exam", "Paid exam"],
      ["no-exam", "No exam"],
      ["proctored", "Proctored"],
      ["project-based", "Projects"],
      ["hands-on-lab", "Hands-on lab"],
      ["timed-assessment", "Timed coding test"],
    ],
  },
  {
    name: "Kind",
    key: "label",
    options: [
      ["free-certificate", "Free certificate"],
      ["paid-certificate", "Paid certificate"],
      ["skill-badge", "Skill badge"],
      ["industry-certification", "Industry certification"],
      ["legacy", "Legacy"],
      ["needs-confirmation", "Needs confirmation"],
    ],
  },
];

const state = { q: "", domain: new Set(), cost: new Set(), label: new Set() };

const paidLabels = new Set(["paid-exam", "paid-certificate", "subscription"]);
const warnLabels = new Set(["needs-confirmation", "legacy", "restricted-audience", "no-certificate"]);

function stat(value, label) {
  return `<div class="stat"><b>${value}</b><span>${label}</span></div>`;
}

function renderStats() {
  const free = data.filter((row) => row.cost_model === "free").length;
  const paidExam = data.filter((row) => row.labels.includes("paid-exam")).length;
  const freeExam = data.filter((row) => row.labels.includes("free-exam")).length;
  const math = data.filter((row) => row.domains.includes("mathematics")).length;
  document.getElementById("stats").innerHTML = [
    stat(data.length, "credentials"),
    stat(free, "free to earn"),
    stat(freeExam, "include a free exam"),
    stat(paidExam, "paid exam"),
    stat(math, "touch mathematics"),
  ].join("");
}

function renderFilters() {
  document.getElementById("groups").innerHTML = groups
    .map((group) => {
      const chips = group.options
        .map(
          ([id, label]) =>
            `<button class="chip" type="button" data-group="${group.key}" data-id="${id}" aria-pressed="false">${label}</button>`
        )
        .join("");
      return `<div class="group"><em>${group.name}</em>${chips}</div>`;
    })
    .join("");
}

function matches(row) {
  if (state.domain.size && ![...state.domain].every((domain) => row.domains.includes(domain))) return false;
  if (state.cost.size && !state.cost.has(row.cost_model)) return false;
  if (state.label.size && ![...state.label].every((label) => row.labels.includes(label))) return false;
  if (!state.q) return true;
  const hay = [
    row.name,
    row.provider,
    row.notes,
    row.categories.join(" "),
    row.labels.join(" "),
    row.exam.fee_note,
  ]
    .join(" ")
    .toLowerCase();
  return state.q.split(/\s+/).every((part) => hay.includes(part));
}

function tagClass(label) {
  if (paidLabels.has(label)) return "tag paid";
  if (warnLabels.has(label)) return "tag warn";
  if (["self-paced", "quiz", "final-exam"].includes(label)) return "tag plain";
  return "tag";
}

function card(row) {
  const examBits = [row.exam.kind];
  if (row.exam.fee !== "none") examBits.push(row.exam.fee);
  if (row.exam.fee_note) examBits.push(row.exam.fee_note);
  const tags = row.labels.map((label) => `<span class="${tagClass(label)}">${label}</span>`).join("");
  return `<article class="card">
    <h2><a href="${row.url}" rel="noreferrer">${row.name}</a></h2>
    <p class="meta">${row.provider} · ${row.level} · ${row.credential_type.replaceAll("-", " ")} · exam: ${examBits.join(" · ")}</p>
    <p class="notes">${row.notes}</p>
    <div class="tags">${tags}</div>
  </article>`;
}

function render() {
  const rows = data.filter(matches);
  document.getElementById("count").textContent = `${rows.length} shown of ${data.length}`;
  document.getElementById("list").innerHTML = rows.map(card).join("") || "<p>No credentials match these filters.</p>";
}

document.getElementById("q").addEventListener("input", (event) => {
  state.q = event.target.value.trim().toLowerCase();
  render();
});

document.getElementById("groups").addEventListener("click", (event) => {
  const button = event.target.closest("button.chip");
  if (!button) return;
  const group = button.dataset.group;
  const id = button.dataset.id;
  if (state[group].has(id)) state[group].delete(id);
  else state[group].add(id);
  button.setAttribute("aria-pressed", state[group].has(id) ? "true" : "false");
  render();
});

renderStats();
renderFilters();
render();
