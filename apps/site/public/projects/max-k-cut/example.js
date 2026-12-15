(() => {
  "use strict";

  const figure = document.getElementById("example");
  const controls = figure.querySelector(".compare-controls");
  const slider = document.getElementById("color-count");
  const less = document.getElementById("less");
  const more = document.getElementById("more");
  const display = document.getElementById("current-count");
  const difference = document.getElementById("difference");

  // All products for 10 <= k <= 100 are below 2^53. Reduce before display.
  function fraction(n, d) {
    let a = n;
    let b = d;
    while (b !== 0) [a, b] = [b, a % b];
    return (n / a) + "/" + (d / a);
  }

  function show(prefix, b, d) {
    document.getElementById(prefix + "-ratio").textContent = fraction(b, d);
    document.getElementById(prefix + "-decimal").textContent = "≈ " + (b / d).toFixed(9);
  }

  function compare() {
    const k = slider.valueAsNumber;
    const ni = 3 * k * k + 15 * k - 14;
    const next = 57 * k * k + 741 * k - 720;
    const n = 114 * ni - 4 * next;
    const d = ni * next;
    display.value = String(k);
    less.disabled = k <= Number(slider.min);
    more.disabled = k >= Number(slider.max);
    show("ni", ni - 4, ni);
    show("new", next - 114, next);
    const exact = document.createElement("b");
    exact.textContent = fraction(n, d);
    difference.replaceChildren("At " + k + " colors the new ratio is smaller by ", exact,
      " (about " + (n / d).toFixed(9) + ").");
  }

  slider.addEventListener("input", compare);
  less.addEventListener("click", () => { slider.stepDown(); compare(); });
  more.addEventListener("click", () => { slider.stepUp(); compare(); });
  compare();
  controls.hidden = false;
})();
