// Ni's (2A₂, N₂, N₂) from research/max-5-cut/reference/ni_family_exact.json.
// Vertex order is three primaries, five globals, then the private auxiliaries.
const typeZero = [
  [0,8,2], [0,9,2], [0,10,2], [0,11,2], [1,10,2], [1,11,2], [1,12,2], [1,13,2],
  [2,8,2], [2,9,2], [2,12,2], [2,13,2], [8,13,2], [8,11,2], [9,10,2], [9,12,2],
  [10,13,2], [11,12,2], [8,6,2], [8,7,2], [9,6,2], [9,7,2], [10,6,2], [10,7,2],
  [11,6,2], [11,7,2], [12,6,2], [12,7,2], [13,6,2], [13,7,2], [6,7,6]
];
const typeOneAndTwo = [
  [0,1,1], [0,2,1], [1,2,1], [8,0,3], [8,1,3], [8,2,3], [8,6,3],
  [8,7,3], [0,6,3], [0,7,3], [1,6,3], [1,7,3], [2,6,3], [2,7,3]
];

// Enumerate every assignment to the auxiliaries, keeping the boundary fixed.
function bestCut(boundary, edges, auxiliaryCount) {
  const colors = [...boundary];
  const count = 5 ** auxiliaryCount;
  let best = 0;
  for (let assignment = 0; assignment < count; assignment++) {
    let digits = assignment;
    for (let j = 0; j < auxiliaryCount; j++) {
      colors[boundary.length + j] = digits % 5;
      digits = Math.floor(digits / 5);
    }
    let cut = 0;
    for (const [u, v, weight] of edges) {
      if (colors[u] !== colors[v]) cut += weight;
    }
    best = Math.max(best, cut);
  }
  return best;
}

const example = document.querySelector("#example");
const selectors = [...example.querySelectorAll("select")];
const scores = example.querySelectorAll("output b");

function updateScores() {
  const [a, b, c, g3, g4] = selectors.map(select => {
    select.dataset.color = select.value;
    return Number(select.value);
  });
  // Globals 0–2 are isolated in Ni's example.
  const boundary = [a, b, c, 0, 1, 2, g3, g4];
  const first = bestCut(boundary, typeZero, 6);
  const other = bestCut(boundary, typeOneAndTwo, 1);
  [first, other, other, first + 2 * other].forEach((value, i) => {
    scores[i].textContent = value;
  });
}

function resetColors() {
  selectors.forEach((select, i) => { select.selectedIndex = i; });
  updateScores();
}

for (const select of selectors) {
  for (let color = 0; color < 5; color++) select.add(new Option(color, color));
  select.addEventListener("change", updateScores);
}
example.querySelector("button").addEventListener("click", resetColors);
resetColors();
example.hidden = false;
