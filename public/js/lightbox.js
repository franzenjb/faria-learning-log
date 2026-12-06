// Site-wide lightbox for lesson images and figures.
// Vanilla JS, attached from the shared page template so every topic and session
// page gets it. Images already wrapped in a link to something other than
// themselves are left alone.
(function () {
  "use strict";

  var items = [];
  var index = 0;
  var lastFocus = null;
  var dialog, stage, captionEl, closeBtn, prevBtn, nextBtn, liveEl;
  var touchX = null;

  function captionFor(el) {
    var fig = el.closest("figure");
    if (fig) {
      var cap = fig.querySelector("figcaption");
      if (cap) return cap.textContent.replace(/\s+/g, " ").trim();
    }
    if (el.tagName === "IMG") {
      return (el.getAttribute("alt") || el.getAttribute("title") || "").trim();
    }
    var labelled = el.getAttribute("aria-labelledby");
    if (labelled) {
      var parts = labelled.split(/\s+/).map(function (id) {
        var n = document.getElementById(id);
        return n ? n.textContent.trim() : "";
      }).filter(Boolean);
      if (parts.length) return parts.join(". ");
    }
    var title = el.querySelector("title");
    if (title) return title.textContent.trim();
    return "";
  }

  function isForeignLink(el) {
    var a = el.closest("a[href]");
    if (!a) return false;
    var href = a.href;
    if (!href || href === a.baseURI + "#" || href === location.href.split("#")[0] + "#") return false;
    if (el.tagName !== "IMG") return true;
    var src = el.currentSrc || el.src;
    if (!src) return true;
    try {
      var h = new URL(href, location.href);
      var s = new URL(src, location.href);
      if (h.pathname === s.pathname && h.origin === s.origin) return false;
    } catch (e) {
      return true;
    }
    return true;
  }

  function collect() {
    items = [];
    var nodes = document.querySelectorAll("main img, main figure > svg, main article > svg, main p > svg");
    nodes.forEach(function (el) {
      if (el.closest("button, .feedback-group, .bar, header, footer, dialog, .text-size-bar")) return;
      if (el.closest("a[href]") && isForeignLink(el)) return;
      if (el.tagName === "IMG") {
        var w = Number(el.getAttribute("width")) || el.naturalWidth || 0;
        var h = Number(el.getAttribute("height")) || el.naturalHeight || 0;
        // Skip tiny decorative icons if both dimensions are known and small.
        if (w && h && w <= 48 && h <= 48) return;
      }
      if (el.tagName === "svg" || el.tagName === "SVG") {
        var box = el.getBoundingClientRect();
        if (box.width && box.height && box.width <= 48 && box.height <= 48) return;
      }
      items.push(el);
    });
  }

  function enableTriggers() {
    items.forEach(function (el, i) {
      el.classList.add("js-lightbox");
      if (!el.hasAttribute("tabindex")) el.setAttribute("tabindex", "0");
      el.setAttribute("role", "button");
      var cap = captionFor(el);
      el.setAttribute("aria-haspopup", "dialog");
      el.setAttribute("aria-controls", "lightbox");
      var label = cap ? "Enlarge image: " + cap : "Enlarge image";
      if (!el.getAttribute("aria-label")) el.setAttribute("aria-label", label);
      el.addEventListener("click", function (e) {
        if (e.defaultPrevented) return;
        e.preventDefault();
        openAt(i);
      });
      el.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          openAt(i);
        }
      });
    });
  }

  function build() {
    dialog = document.createElement("dialog");
    dialog.id = "lightbox";
    dialog.className = "lightbox";
    dialog.setAttribute("aria-modal", "true");
    dialog.setAttribute("aria-labelledby", "lightbox-caption");

    closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.className = "lightbox-close";
    closeBtn.setAttribute("aria-label", "Close");
    closeBtn.innerHTML = "<span aria-hidden=\"true\">×</span>";

    prevBtn = document.createElement("button");
    prevBtn.type = "button";
    prevBtn.className = "lightbox-nav lightbox-prev";
    prevBtn.setAttribute("aria-label", "Previous image");
    prevBtn.innerHTML = "<span aria-hidden=\"true\">‹</span>";

    nextBtn = document.createElement("button");
    nextBtn.type = "button";
    nextBtn.className = "lightbox-nav lightbox-next";
    nextBtn.setAttribute("aria-label", "Next image");
    nextBtn.innerHTML = "<span aria-hidden=\"true\">›</span>";

    stage = document.createElement("div");
    stage.className = "lightbox-stage";

    captionEl = document.createElement("p");
    captionEl.id = "lightbox-caption";
    captionEl.className = "lightbox-caption";

    liveEl = document.createElement("div");
    liveEl.className = "lightbox-live";
    liveEl.setAttribute("aria-live", "polite");

    dialog.appendChild(closeBtn);
    dialog.appendChild(prevBtn);
    dialog.appendChild(nextBtn);
    dialog.appendChild(stage);
    dialog.appendChild(captionEl);
    dialog.appendChild(liveEl);
    document.body.appendChild(dialog);

    closeBtn.addEventListener("click", close);
    prevBtn.addEventListener("click", function (e) { e.stopPropagation(); show(index - 1); });
    nextBtn.addEventListener("click", function (e) { e.stopPropagation(); show(index + 1); });

    dialog.addEventListener("click", function (e) {
      if (e.target === dialog || e.target === stage) close();
    });
    dialog.addEventListener("cancel", function (e) {
      e.preventDefault();
      close();
    });
    dialog.addEventListener("keydown", function (e) {
      if (!dialog.open) return;
      if (e.key === "Escape") { e.preventDefault(); close(); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); show(index - 1); }
      else if (e.key === "ArrowRight") { e.preventDefault(); show(index + 1); }
      else if (e.key === "Home") { e.preventDefault(); show(0); }
      else if (e.key === "End") { e.preventDefault(); show(items.length - 1); }
    });

    dialog.addEventListener("touchstart", function (e) {
      if (e.changedTouches.length === 1) touchX = e.changedTouches[0].clientX;
    }, { passive: true });
    dialog.addEventListener("touchend", function (e) {
      if (touchX === null || e.changedTouches.length !== 1) { touchX = null; return; }
      var dx = e.changedTouches[0].clientX - touchX;
      touchX = null;
      if (Math.abs(dx) < 40) return;
      if (dx < 0) show(index + 1);
      else show(index - 1);
    }, { passive: true });
  }

  function render() {
    var el = items[index];
    stage.replaceChildren();
    if (!el) return;
    if (el.tagName === "IMG") {
      var img = document.createElement("img");
      img.src = el.currentSrc || el.src;
      img.alt = el.getAttribute("alt") || "";
      img.className = "lightbox-image";
      stage.appendChild(img);
    } else {
      var clone = el.cloneNode(true);
      clone.removeAttribute("id");
      clone.removeAttribute("tabindex");
      clone.removeAttribute("role");
      clone.removeAttribute("aria-haspopup");
      clone.removeAttribute("aria-controls");
      clone.removeAttribute("aria-label");
      clone.classList.remove("js-lightbox");
      clone.classList.add("lightbox-image");
      clone.setAttribute("aria-hidden", "true");
      clone.querySelectorAll("[id]").forEach(function (n) { n.removeAttribute("id"); });
      stage.appendChild(clone);
    }
    var cap = captionFor(el);
    captionEl.textContent = cap;
    captionEl.hidden = !cap;
    var many = items.length > 1;
    prevBtn.hidden = !many;
    nextBtn.hidden = !many;
    prevBtn.disabled = false;
    nextBtn.disabled = false;
    liveEl.textContent = many ? (index + 1) + " of " + items.length : "";
    dialog.setAttribute("aria-label", cap ? cap : "Enlarged image");
  }

  function show(i) {
    if (!items.length) return;
    index = (i + items.length) % items.length;
    render();
  }

  function openAt(i) {
    if (!items.length) return;
    lastFocus = document.activeElement;
    index = i;
    render();
    if (typeof dialog.showModal === "function") dialog.showModal();
    else dialog.setAttribute("open", "");
    document.body.classList.add("lightbox-open");
    closeBtn.focus();
  }

  function close() {
    if (!dialog.open && !dialog.hasAttribute("open")) return;
    if (typeof dialog.close === "function") dialog.close();
    else dialog.removeAttribute("open");
    document.body.classList.remove("lightbox-open");
    stage.replaceChildren();
    if (lastFocus && typeof lastFocus.focus === "function") lastFocus.focus();
    lastFocus = null;
  }

  function init() {
    collect();
    if (!items.length) return;
    build();
    enableTriggers();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
