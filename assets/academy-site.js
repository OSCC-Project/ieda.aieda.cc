(() => {
  const root = document.documentElement;
  const menuBtn = document.querySelector("[data-ac-menu]");
  const links = document.querySelector(".ac-nav-links");
  const themeButtons = [...document.querySelectorAll("[data-theme-toggle]")];

  const applyTheme = (theme) => {
    root.dataset.theme = theme;
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = theme === "dark" ? "#060b10" : "#f8fafc";
    themeButtons.forEach((btn) => {
      btn.textContent = theme === "dark" ? "☼" : "☾";
      btn.setAttribute(
        "aria-label",
        theme === "dark" ? "切换到亮色模式" : "切换到暗色模式",
      );
      btn.title = theme === "dark" ? "亮色模式" : "暗色模式";
    });
  };

  // Prefer shared product-site preference; fall back to system preference.
  const savedTheme = localStorage.getItem("ieda-ai-theme");
  const preferredTheme =
    savedTheme ||
    (window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
  applyTheme(preferredTheme);

  themeButtons.forEach((btn) => {
    if (btn.dataset.acThemeBound === "1") return;
    btn.dataset.acThemeBound = "1";
    btn.addEventListener("click", (event) => {
      event.preventDefault();
      const next = root.dataset.theme === "dark" ? "light" : "dark";
      localStorage.setItem("ieda-ai-theme", next);
      applyTheme(next);
    });
  });

  menuBtn?.addEventListener("click", () => {
    const open = links?.classList.toggle("open") ?? false;
    menuBtn.setAttribute("aria-expanded", String(open));
  });

  document.querySelectorAll(".ac-drop").forEach((drop) => {
    const toggle = drop.querySelector(".ac-drop-toggle");
    if (!toggle) return;
    toggle.addEventListener("click", (event) => {
      const isLink = toggle instanceof HTMLAnchorElement;
      const mobileOpen = links?.classList.contains("open");
      const coarse = window.matchMedia("(pointer: coarse)").matches;
      if (isLink && !(mobileOpen || coarse)) return;
      if (isLink && (mobileOpen || coarse) && !drop.classList.contains("open")) {
        event.preventDefault();
      } else if (!isLink) {
        event.preventDefault();
      } else {
        return;
      }
      const willOpen = !drop.classList.contains("open");
      document.querySelectorAll(".ac-drop.open").forEach((other) => {
        if (other !== drop) {
          other.classList.remove("open");
          other.querySelector(".ac-drop-toggle")?.setAttribute("aria-expanded", "false");
        }
      });
      drop.classList.toggle("open", willOpen);
      toggle.setAttribute("aria-expanded", String(willOpen));
    });
  });

  document.addEventListener("click", (event) => {
    const target = event.target;
    if (!(target instanceof Node)) return;
    if (!document.querySelector(".ac-nav")?.contains(target)) {
      document.querySelectorAll(".ac-drop.open").forEach((drop) => {
        drop.classList.remove("open");
        drop.querySelector(".ac-drop-toggle")?.setAttribute("aria-expanded", "false");
      });
    }
  });

  // Mark active top-level link by path prefix
  const path = location.pathname;
  document.querySelectorAll(".ac-nav-links > a[href]").forEach((a) => {
    const href = a.getAttribute("href") || "";
    if (href.length > 1 && path.startsWith(href.replace(/\/$/, ""))) {
      a.classList.add("is-active");
    }
  });

  // Highlight on-this-page TOC while scrolling
  const tocLinks = [...document.querySelectorAll(".ai-toc a[href^='#']")];
  if (tocLinks.length) {
    const map = tocLinks
      .map((a) => {
        const id = decodeURIComponent((a.getAttribute("href") || "").slice(1));
        const el = document.getElementById(id);
        return el ? { a, el } : null;
      })
      .filter(Boolean);
    const sync = () => {
      let current = map[0];
      for (const item of map) {
        if (item.el.getBoundingClientRect().top <= 120) current = item;
      }
      tocLinks.forEach((a) => a.classList.remove("active"));
      current?.a.classList.add("active");
    };
    sync();
    window.addEventListener("scroll", sync, { passive: true });
  }

  // Keep active chapter link visible in side tree
  const activeSide = document.querySelector(".ai-sidetree a.active");
  activeSide?.scrollIntoView({ block: "nearest" });
})();
