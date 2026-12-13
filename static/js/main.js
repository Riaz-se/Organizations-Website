document.addEventListener("DOMContentLoaded", function () {
  // Add small client-side enhancements here as the site grows.
  document.querySelectorAll('a[target="_blank"]').forEach(function (link) {
    link.setAttribute("rel", "noopener noreferrer");
  });
});
