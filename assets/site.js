/* Themenumschaltung. Der Startwert wird bereits im Dokumentkopf gesetzt,
   damit beim Laden kein Wechsel sichtbar aufblitzt. */
(function () {
  "use strict";

  var STORAGE_KEY = "mdds-theme";
  var root = document.documentElement;

  function current() {
    return root.getAttribute("data-theme") === "dark" ? "dark" : "light";
  }

  function render(button, label) {
    var dark = current() === "dark";
    button.setAttribute("aria-pressed", dark ? "true" : "false");
    button.setAttribute("aria-label", dark ? "Zur hellen Darstellung wechseln"
                                           : "Zur dunklen Darstellung wechseln");
    label.textContent = dark ? "Hell" : "Dunkel";
  }

  function init() {
    var buttons = document.querySelectorAll("[data-theme-toggle]");
    Array.prototype.forEach.call(buttons, function (button) {
      var label = button.querySelector("[data-theme-label]");
      if (!label) { return; }
      render(button, label);
      button.addEventListener("click", function () {
        var next = current() === "dark" ? "light" : "dark";
        root.setAttribute("data-theme", next);
        try { localStorage.setItem(STORAGE_KEY, next); } catch (e) { /* ohne Speicher weiter */ }
        render(button, label);
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
}());
