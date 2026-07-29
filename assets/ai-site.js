(() => {
  const root = document.documentElement;
  const themeButton = document.querySelector("[data-theme-toggle]");
  const menuButton = document.querySelector("[data-menu-toggle]");
  const navLinks = document.querySelector(".ai-nav-links");
  const nav = document.querySelector(".ai-nav");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  const applyTheme = (theme) => {
    root.dataset.theme = theme;
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) {
      meta.content = theme === "dark" ? "#060b10" : "#f8fafc";
    }
    if (themeButton) {
      themeButton.textContent = theme === "dark" ? "☼" : "☾";
      themeButton.setAttribute(
        "aria-label",
        theme === "dark" ? "Switch to light theme" : "Switch to dark theme",
      );
    }
  };

  const savedTheme = localStorage.getItem("ieda-ai-theme");
  const preferredTheme =
    savedTheme ||
    (window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
  applyTheme(preferredTheme);

  themeButton?.addEventListener("click", () => {
    const next = root.dataset.theme === "dark" ? "light" : "dark";
    localStorage.setItem("ieda-ai-theme", next);
    applyTheme(next);
  });

  menuButton?.addEventListener("click", () => {
    const open = navLinks?.classList.toggle("open") ?? false;
    menuButton.setAttribute("aria-expanded", String(open));
    // close dropdowns when opening mobile menu
    if (!open) {
      document.querySelectorAll(".ai-drop.open").forEach((drop) => {
        drop.classList.remove("open");
        drop.querySelector(".ai-drop-toggle")?.setAttribute("aria-expanded", "false");
      });
    }
  });

  // Desktop: hover opens dropdown (no click needed). Mobile/touch: tap toggles.
  // Toggle may be <a href> — on desktop, click still navigates to the section hub.
  const desktopHoverMq = window.matchMedia(
    "(hover: hover) and (pointer: fine) and (min-width: 1021px)",
  );
  const isDesktopHover = () => desktopHoverMq.matches;

  const closeDrop = (drop) => {
    drop.classList.remove("open");
    drop.querySelector(".ai-drop-toggle")?.setAttribute("aria-expanded", "false");
  };
  const openDrop = (drop) => {
    document.querySelectorAll(".ai-drop.open").forEach((other) => {
      if (other !== drop) closeDrop(other);
    });
    drop.classList.add("open");
    drop.querySelector(".ai-drop-toggle")?.setAttribute("aria-expanded", "true");
  };

  document.querySelectorAll(".ai-drop").forEach((drop) => {
    const toggle = drop.querySelector(".ai-drop-toggle");
    if (!toggle) return;
    let closeTimer = 0;

    drop.addEventListener("mouseenter", () => {
      if (!isDesktopHover()) return;
      window.clearTimeout(closeTimer);
      openDrop(drop);
    });
    drop.addEventListener("mouseleave", () => {
      if (!isDesktopHover()) return;
      window.clearTimeout(closeTimer);
      closeTimer = window.setTimeout(() => closeDrop(drop), 140);
    });

    toggle.addEventListener("click", (event) => {
      const isLink = toggle instanceof HTMLAnchorElement;
      const mobileMenuOpen = navLinks?.classList.contains("open");
      const coarse = window.matchMedia("(pointer: coarse)").matches;
      if (isLink && isDesktopHover() && !(mobileMenuOpen || coarse)) {
        // Desktop hover menus: allow navigation to the hub page.
        return;
      }
      if (isLink && (mobileMenuOpen || coarse || !isDesktopHover())) {
        // Touch / narrow: first tap opens submenu; second tap on open item navigates.
        if (!drop.classList.contains("open")) {
          event.preventDefault();
        } else {
          return;
        }
      } else {
        event.preventDefault();
      }
      const willOpen = !drop.classList.contains("open");
      document.querySelectorAll(".ai-drop.open").forEach((other) => {
        if (other !== drop) closeDrop(other);
      });
      drop.classList.toggle("open", willOpen);
      toggle.setAttribute("aria-expanded", String(willOpen));
    });
  });

  document.addEventListener("click", (event) => {
    const target = event.target;
    if (!(target instanceof Element)) return;
    if (target.closest(".ai-drop")) return;
    document.querySelectorAll(".ai-drop.open").forEach((drop) => {
      drop.classList.remove("open");
      drop.querySelector(".ai-drop-toggle")?.setAttribute("aria-expanded", "false");
    });
  });

  navLinks?.addEventListener("click", (event) => {
    if (event.target instanceof HTMLAnchorElement) {
      navLinks.classList.remove("open");
      menuButton?.setAttribute("aria-expanded", "false");
      document.querySelectorAll(".ai-drop.open").forEach((drop) => {
        drop.classList.remove("open");
        drop.querySelector(".ai-drop-toggle")?.setAttribute("aria-expanded", "false");
      });
    }
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      navLinks?.classList.remove("open");
      menuButton?.setAttribute("aria-expanded", "false");
      document.querySelectorAll(".ai-drop.open").forEach((drop) => {
        drop.classList.remove("open");
        drop.querySelector(".ai-drop-toggle")?.setAttribute("aria-expanded", "false");
      });
    }
  });

  // Progress bar + scrolled nav
  const progress = document.createElement("div");
  progress.className = "ai-progress";
  progress.setAttribute("aria-hidden", "true");
  document.body.appendChild(progress);

  const updateScrollChrome = () => {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const ratio = max > 0 ? Math.min(window.scrollY / max, 1) : 0;
    progress.style.width = `${ratio * 100}%`;
    nav?.classList.toggle("scrolled", window.scrollY > 12);
  };
  updateScrollChrome();
  window.addEventListener("scroll", updateScrollChrome, { passive: true });

  // Pointer spotlight
  if (!reducedMotion && window.matchMedia("(pointer: fine)").matches) {
    const spot = document.createElement("div");
    spot.className = "ai-spotlight";
    spot.setAttribute("aria-hidden", "true");
    document.body.appendChild(spot);
    let raf = 0;
    let x = 0;
    let y = 0;
    window.addEventListener(
      "pointermove",
      (event) => {
        x = event.clientX;
        y = event.clientY;
        document.body.classList.add("is-pointer-ready");
        if (raf) return;
        raf = requestAnimationFrame(() => {
          spot.style.left = `${x}px`;
          spot.style.top = `${y}px`;
          raf = 0;
        });
      },
      { passive: true },
    );
  }

  // Stagger delays for sibling reveals
  document.querySelectorAll(".ai-bento, .ai-metrics, .ai-flow, .ai-child-grid").forEach((group) => {
    [...group.querySelectorAll(".ai-reveal, .ai-card, .ai-metric, .ai-flow-step, .ai-child-card")]
      .slice(0, 8)
      .forEach((el, index) => {
        if (!el.classList.contains("ai-reveal")) el.classList.add("ai-reveal");
        if (!el.dataset.delay) el.dataset.delay = String((index % 5) + 1);
      });
  });

  const revealElements = [...document.querySelectorAll(".ai-reveal")];
  if (reducedMotion || !("IntersectionObserver" in window)) {
    revealElements.forEach((element) => element.classList.add("visible"));
  } else {
    const revealObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.08 },
    );
    revealElements.forEach((element) => revealObserver.observe(element));
  }

  const counters = [...document.querySelectorAll("[data-count]")];
  const animateCounter = (element) => {
    const target = Number(element.dataset.count);
    if (!Number.isFinite(target)) return;
    const suffix = element.dataset.suffix || "";
    if (reducedMotion) {
      element.textContent = `${target}${suffix}`;
      return;
    }
    const duration = 1100;
    const startedAt = performance.now();
    const tick = (now) => {
      const progressValue = Math.min((now - startedAt) / duration, 1);
      const eased = 1 - Math.pow(1 - progressValue, 3);
      element.textContent = `${Math.round(target * eased)}${suffix}`;
      if (progressValue < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };

  if ("IntersectionObserver" in window && !reducedMotion) {
    const counterObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          animateCounter(entry.target);
          observer.unobserve(entry.target);
        });
      },
      { threshold: 0.5 },
    );
    counters.forEach((counter) => counterObserver.observe(counter));
  } else {
    counters.forEach(animateCounter);
  }

  // Active TOC highlighting
  const tocLinks = [...document.querySelectorAll(".ai-toc a[href^='#']")];
  if (tocLinks.length && "IntersectionObserver" in window) {
    const map = new Map();
    tocLinks.forEach((link) => {
      const id = decodeURIComponent(link.getAttribute("href").slice(1));
      const target = document.getElementById(id);
      if (target) map.set(target, link);
    });
    const tocObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          tocLinks.forEach((link) => link.classList.remove("active"));
          map.get(entry.target)?.classList.add("active");
        });
      },
      { rootMargin: "-20% 0px -65% 0px", threshold: 0.01 },
    );
    map.forEach((_, section) => tocObserver.observe(section));
  }

  // Simple tabs
  document.querySelectorAll("[data-tabs]").forEach((rootEl) => {
    const tabs = [...rootEl.querySelectorAll("[data-tab]")];
    const panels = [...rootEl.querySelectorAll("[data-panel]")];
    tabs.forEach((tab) => {
      tab.addEventListener("click", () => {
        const id = tab.dataset.tab;
        tabs.forEach((item) => item.classList.toggle("active", item === tab));
        panels.forEach((panel) => {
          panel.hidden = panel.dataset.panel !== id;
        });
      });
    });
  });

  // Mark current nav link / open parent dropdown label
  const path = location.pathname.replace(/index\.html$/, "").replace(/\/$/, "") || "/";
  document.querySelectorAll(".ai-nav-links a").forEach((link) => {
    try {
      const href = new URL(link.href).pathname.replace(/index\.html$/, "").replace(/\/$/, "") || "/";
      if (path === href || (href !== "/" && path.startsWith(href))) {
        link.style.color = "var(--ai-accent)";
        const drop = link.closest(".ai-drop");
        const toggle = drop?.querySelector(".ai-drop-toggle");
        if (toggle instanceof HTMLElement) toggle.style.color = "var(--ai-accent)";
      }
    } catch (_) {
      /* ignore */
    }
  });

  // Paper matrix filters
  document.querySelectorAll("[data-paper-filters]").forEach((bar) => {
    const grid = document.querySelector("[data-paper-grid]");
    if (!grid) return;
    const buttons = [...bar.querySelectorAll("[data-filter]")];
    const cards = [...grid.querySelectorAll(".ai-research-card")];
    buttons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const filter = btn.dataset.filter || "all";
        buttons.forEach((b) => b.classList.toggle("active", b === btn));
        cards.forEach((card) => {
          if (filter === "all") {
            card.style.display = "";
            return;
          }
          const kind = card.dataset.kind || "";
          const year = card.dataset.year || "";
          const venue = card.dataset.venue || "";
          const hit = kind === filter || year === filter || venue === filter;
          card.style.display = hit ? "" : "none";
        });
      });
    });
  });

  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.getRegistrations().then((regs) => {
      regs.forEach((reg) => reg.unregister());
    });
    if (window.caches) {
      caches.keys().then((keys) => keys.forEach((key) => caches.delete(key)));
    }
  }
})();

