// A long table shows only its first rows, and a button below it shows all of them.
// Without JavaScript, in a printout, and for a link or a search into a hidden row, the whole table is visible.
const MOST_ROWS = 10; // a table with more rows than this gets the button
const FIRST_ROWS = 6;

function shorten(table) {
  const rows = [...table.querySelectorAll("tbody > tr")];
  if (rows.length <= MOST_ROWS || table.dataset.long) return;
  table.dataset.long = "closed";
  rows.slice(FIRST_ROWS).forEach((row) => row.classList.add("long-table__more"));

  const button = document.createElement("button");
  button.type = "button";
  button.className = "long-table__button";
  const show = (all) => {
    table.dataset.long = all ? "open" : "closed";
    button.textContent = all ? "Show fewer rows" : `Show all ${rows.length} rows`;
    button.setAttribute("aria-expanded", String(all));
  };
  button.addEventListener("click", () => {
    const all = table.dataset.long === "closed";
    show(all);
    if (!all) table.scrollIntoView({ block: "nearest" });
  });
  (table.closest(".md-typeset__scrollwrap") || table).after(button);

  const hidden = rows.slice(FIRST_ROWS);
  const target = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
  show(hidden.some((row) => (target && row.contains(target)) || row.querySelector("mark")));
}

// Material loads the next page without a reload, and then tells it here.
document$.subscribe(() => document.querySelectorAll(".md-typeset table:not([class])").forEach(shorten));
