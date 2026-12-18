"use strict";

const art = document.querySelector(".print img");
art.addEventListener("error", () => { art.hidden = true; });
if (art.complete && !art.naturalWidth) art.hidden = true;

const frames = [...document.querySelectorAll(".frame")];
const stages = document.querySelector("#stages");
const back = document.querySelector("#back");
const forward = document.querySelector("#forward");
let step = 0;

function show(index) {
  step = index;
  frames.forEach((frame, i) => {
    frame.hidden = i !== step;
    stages.children[i].setAttribute("aria-pressed", String(i === step));
  });
  document.querySelector("#counter").textContent = `Stage ${step + 1} of ${frames.length} · ${frames[step].dataset.stage}`;
  back.disabled = step === 0;
  forward.textContent = step === frames.length - 1 ? "Restart review" : "Next stage";
}

frames.forEach((frame, i) => {
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = frame.dataset.stage;
  button.addEventListener("click", () => show(i));
  stages.append(button);
});
back.addEventListener("click", () => show(step - 1));
forward.addEventListener("click", () => show((step + 1) % frames.length));
show(0);
stages.hidden = document.querySelector(".playback").hidden = false;

const samples = document.querySelector(".samples");
function measure(choice) {
  for (const button of samples.children) button.setAttribute("aria-pressed", String(button === choice));
  const reads = Number(choice.textContent);
  document.querySelector("#measurement").textContent =
    `${reads} → 1. ${reads - 1} reads saved. Both versions caught the edit.`;
}
for (const button of samples.children) button.addEventListener("click", () => measure(button));
measure(samples.lastElementChild);
samples.hidden = false;

document.querySelectorAll("[data-copy]").forEach(button => {
  if (!navigator.clipboard) return;
  button.hidden = false;
  const label = button.textContent;
  let timer;
  button.addEventListener("click", async () => {
    const source = document.getElementById(button.dataset.copy);
    const status = document.querySelector("#copy-status");
    try {
      await navigator.clipboard.writeText(source.textContent.trim());
      button.textContent = "Copied";
      status.textContent = "Copied to clipboard.";
    } catch {
      const range = document.createRange();
      range.selectNodeContents(source);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent = "Text selected";
      status.textContent = "Use the copy command to copy the selected text.";
    }
    clearTimeout(timer);
    timer = setTimeout(() => { button.textContent = label; status.textContent = ""; }, 2500);
  });
});
