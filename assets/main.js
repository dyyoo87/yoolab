// Mobile menu toggle, current-page highlight, footer year.
document.addEventListener("DOMContentLoaded", function () {
  var toggle = document.querySelector(".nav-toggle");
  var links = document.querySelector(".nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open);
    });
  }

  var page = location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll(".nav-links > li > a").forEach(function (a) {
    var href = a.getAttribute("href");
    if (href === page || (href === "research.html" && page.indexOf("research-") === 0)) a.classList.add("active");
  });

  if (page === "join.html" || page === "bse.html") {
    var lab = document.querySelector(".nav-label");
    if (lab) lab.classList.add("active");
  }

  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
});
