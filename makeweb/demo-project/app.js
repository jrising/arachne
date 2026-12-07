"use strict";

const counter = document.querySelector("#count");

counter.addEventListener("click", () => {
  counter.textContent = String(Number(counter.textContent) + 1);
});
