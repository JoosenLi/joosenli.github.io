---
permalink: /
title: ""
excerpt: ""
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

<span class='anchor' id='about-me'></span>

👋I am a **PhD student  in the [MIND Team](https://mind.gitlabpages.inria.fr/team_page/) at CEA / Inria**, based in Paris, and enrolled at **Université Paris-Saclay**. My PhD is supervised by **Dr. Philippe Ciuciu** and **Dr. Chaithya G. R.**, focusing on advanced methods for **functional brain MRI**.

My research centers on **deep learning for accelerated whole-brain, high-resolution functional MRI reconstruction**, with a particular emphasis on combining self-supervised learning and transfer learning with physical modeling of MRI reconstruction. My main research interests include:


- **Continuous, analytical representations** for MRI reconstruction and simulation

<figure class="approach">
  <p class="approach__title">A brain is continuous. Voxels are not.</p>
  <p class="approach__lead">MRI software usually cuts the brain into a grid of voxels. I describe it as one continuous object, linked directly to what the scanner measures.</p>
  <div class="approach__tabs" role="tablist" aria-label="Two directions" hidden>
    <button type="button" role="tab" id="approach-tab-1" aria-controls="approach-panel-1" aria-selected="true">Reconstruction<small>from signal to image</small></button>
    <button type="button" role="tab" id="approach-tab-2" aria-controls="approach-panel-2" aria-selected="false" tabindex="-1">Simulation<small>from brain to signal</small></button>
  </div>
  <div class="approach__panels">
    <div class="approach__panel is-active" id="approach-panel-1" role="tabpanel" aria-labelledby="approach-tab-1">
      <div class="approach__row">
        <div class="approach__text"><b>Voxels from the start</b><p>The image is a grid of small blocks.</p></div>
        <div class="approach__flow"><span class="approach__tile approach__tile--signal"><img src="/images/approach/signal.webp" width="280" height="280" alt="Raw MRI signal" loading="lazy" decoding="async"><small>scanner signal</small></span><span class="approach__track approach__track--square" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile"><img src="/images/approach/voxel.webp" width="280" height="280" alt="A brain image made of voxels" loading="lazy" decoding="async"><small>blocky image</small></span></div>
      </div>
      <div class="approach__row">
        <div class="approach__text"><b>Continuous, but through a grid</b><p>The image is smooth, yet it is still cut into voxels to meet the signal.</p></div>
        <div class="approach__flow"><span class="approach__tile approach__tile--signal"><img src="/images/approach/signal.webp" width="280" height="280" alt="Raw MRI signal" loading="lazy" decoding="async"><small>scanner signal</small></span><span class="approach__track" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile approach__tile--grid"><img src="/images/approach/voxel.webp" width="280" height="280" alt="The brain cut into voxels" loading="lazy" decoding="async"><small>voxel grid</small></span><span class="approach__track approach__track--square approach__track--image" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile"><img src="/images/approach/smooth.webp" width="280" height="280" alt="A smooth brain image" loading="lazy" decoding="async"><small>smooth image</small></span></div>
      </div>
      <div class="approach__row approach__row--ours">
        <div class="approach__text"><span class="approach__badge">Our approach</span><b>Continuous all the way</b><p>Image and signal are two views of the same object. No grid in between.</p></div>
        <div class="approach__flow"><span class="approach__tile approach__tile--signal"><img src="/images/approach/signal.webp" width="280" height="280" alt="Raw MRI signal" loading="lazy" decoding="async"><small>scanner signal</small></span><span class="approach__track approach__track--long" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile"><img src="/images/approach/gaussians.webp" width="280" height="280" alt="A brain described by smooth, continuous functions" loading="lazy" decoding="async"><small>continuous brain</small></span></div>
      </div>
      <p class="approach__goal"><strong>The goal:</strong> accurate brain images from faster scans.</p>
    </div>
    <div class="approach__panel" id="approach-panel-2" role="tabpanel" aria-labelledby="approach-tab-2">
      <div class="approach__row">
        <div class="approach__text"><b>Through a grid</b><p>The brain is cut into voxels first, and the grid leaves its own errors in the signal.</p></div>
        <div class="approach__flow"><span class="approach__tile"><img src="/images/approach/smooth.webp" width="280" height="280" alt="A brain" loading="lazy" decoding="async"><small>brain</small></span><span class="approach__track approach__track--image" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile approach__tile--grid"><img src="/images/approach/voxel.webp" width="280" height="280" alt="The brain cut into voxels" loading="lazy" decoding="async"><small>voxel grid</small></span><span class="approach__track approach__track--square" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile approach__tile--signal"><img src="/images/approach/ghost.webp" width="280" height="280" alt="A simulated signal with errors from the grid" loading="lazy" decoding="async"><small>signal with errors</small></span></div>
      </div>
      <div class="approach__row approach__row--ours">
        <div class="approach__text"><span class="approach__badge">Our approach</span><b>Continuous all the way</b><p>One continuous brain, scanned again and again with any contrast, coils or motion.</p></div>
        <div class="approach__flow"><span class="approach__tile"><img src="/images/approach/head.webp" width="280" height="280" alt="A head described by smooth, continuous functions" loading="lazy" decoding="async"><small>continuous brain</small></span><span class="approach__track approach__track--long approach__track--back" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile approach__tile--signal"><img src="/images/approach/signal.webp" width="280" height="280" alt="The simulated signal" loading="lazy" decoding="async"><small>clean signal</small></span></div>
      </div>
      <p class="approach__goal"><strong>The goal:</strong> test data we can trust to judge new methods.</p>
    </div>
  </div>
</figure>
<script>
(function () {
  const figure = document.querySelector(".approach");
  const tabs = Array.prototype.slice.call(figure.querySelectorAll("[role=tab]"));
  figure.querySelector(".approach__tabs").hidden = false;
  figure.classList.add("is-ready");

  function show(tab) {
    tabs.forEach(function (other) {
      const on = other === tab;
      other.setAttribute("aria-selected", String(on));
      other.tabIndex = on ? 0 : -1;
      document.getElementById(other.getAttribute("aria-controls")).classList.toggle("is-active", on);
    });
  }

  tabs.forEach(function (tab, index) {
    tab.addEventListener("click", function () { show(tab); });
    tab.addEventListener("keydown", function (event) {
      if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
      const next = tabs[1 - index];
      show(next);
      next.focus();
    });
  });

  // The dots move only while the figure is on screen.
  new IntersectionObserver(function (entries) {
    figure.classList.toggle("is-playing", entries[entries.length - 1].isIntersecting);
  }).observe(figure);
}());
</script>

- **Joint optimization of non-Cartesian trajectories and physics-driven fMRI reconstruction**

<figure class="research-overview">
  <img class="only-light" src="/images/location-fMRI-Reconstruction.png" alt="Overview of the role of fMRI reconstruction in the imaging and analysis pipeline">
  <img class="only-dark" src="/images/location-fMRI-Reconstruction-dark.webp" alt="Overview of the role of fMRI reconstruction in the imaging and analysis pipeline">
</figure>

- **Foundation models** for brain imaging
- fMRI based **brain decoding**
- Future extensions toward **non-invasive brain-computer interfaces**

I am also passionate about **open-source scientific software** and actively contribute to projects such as **[MRI-NUFFT](https://github.com/mind-inria/mri-nufft)** and **[SNAKE](https://github.com/mind-inria/snake-fmri)**. 

Before starting my PhD in France, I worked on spectral CT and low-field MRI Reconstruction at the Shenzhen Institutes of Advanced Technology (Chinese Academy of Sciences), supervised by Dr. Dong Liang and Dr. Yinsheng Li.

You can find my **[CV](/files/CV-Qiaoxin.pdf)**, my **[LinkedIn](https://www.linkedin.com/in/qiaoxin-li-37a177310/)**, and **[GitHub](https://github.com/joosenli)** here.


🧩Beyond research, I also enjoy a variety of activities that keep my life balanced and inspiring:

<section class="life-dashboard" aria-labelledby="life-dashboard-title">
  <details class="life-dashboard__egg">
    <summary>
      <h2 id="life-dashboard-title">Life Dashboard</h2>
      <span class="life-dashboard__spark" aria-hidden="true">✦</span>
    </summary>
    <p>Good ideas often flicker into view mid-run or beside a train window, then settle after a generous meal or a close conversation with nature.</p>
  </details>
  <div class="life-dashboard__grid">
    <button class="life-card life-card--button life-gallery__open" type="button" data-gallery="lens" aria-haspopup="dialog" aria-controls="life-gallery">
      {% assign cover = site.data.galleries.lens.photos | where: "cover", true | first %}
      <span class="life-card__photos" aria-hidden="true"><img src="{{ cover.file | split: '/' | last | prepend: '/images/galleries/covers/' }}" alt=""></span>
      <span class="life-card__icon" aria-hidden="true">📷</span>
      <span class="life-card__title">Lens</span>
      <span class="life-card__hint">light, details, quiet moments</span>
      <p>Still moved by slow sunrises, sudden rainbows, and quiet snow-capped mountains.</p>
      <span class="life-card__ref">Open photo wall</span>
    </button>
    <button class="life-card life-card--button life-gallery__open" type="button" data-gallery="travel" aria-haspopup="dialog" aria-controls="life-gallery">
      {% assign cover = site.data.galleries.travel.photos | where: "cover", true | first %}
      <span class="life-card__photos" aria-hidden="true"><img src="{{ cover.file | split: '/' | last | prepend: '/images/galleries/covers/' }}" alt=""></span>
      <span class="life-card__icon" aria-hidden="true">🚗</span>
      <span class="life-card__title">Roads</span>
      <span class="life-card__hint">travel, trains, open air</span>
      <p>Road trips, train windows, travel, and movies help me reset perspective after dense research weeks.</p>
      <span class="life-card__ref">Open photo wall</span>
    </button>
    <button class="life-card life-card--button life-gallery__open" type="button" data-gallery="kitchen" aria-haspopup="dialog" aria-controls="life-gallery">
      {% assign cover = site.data.galleries.kitchen.photos | where: "cover", true | first %}
      <span class="life-card__photos" aria-hidden="true"><img src="{{ cover.file | split: '/' | last | prepend: '/images/galleries/covers/' }}" alt=""></span>
      <span class="life-card__icon" aria-hidden="true">🍳</span>
      <span class="life-card__title">Kitchen</span>
      <span class="life-card__hint">small experiments, big appetite</span>
      <p>I like cooking because I like eating first, and the best recipes are often the ones that bring friends to the table.</p>
      <span class="life-card__ref">Open photo wall</span>
    </button>
    <button class="life-card life-card--button life-gallery__open" type="button" data-gallery="run" aria-haspopup="dialog" aria-controls="life-gallery">
      {% assign cover = site.data.galleries.run.photos | where: "cover", true | first %}
      <span class="life-card__photos" aria-hidden="true"><img src="{{ cover.file | split: '/' | last | prepend: '/images/galleries/covers/' }}" alt=""></span>
      <span class="life-card__icon" aria-hidden="true">🏃</span>
      <span class="life-card__title">Running</span>
      <span class="life-card__hint">rhythm, breath, distance</span>
      <p>Long-distance running gives me a steady rhythm and a quiet sense of vitality, from marathons to ordinary training days.</p>
      <span class="life-card__ref">Open photo wall</span>
    </button>
  </div>
</section>

<dialog class="kitchen-gallery" id="life-gallery" aria-labelledby="life-gallery-title">
  <div class="kitchen-gallery__panel">
    <header class="kitchen-gallery__header">
      <div>
        <h3 id="life-gallery-title">Photo Wall</h3>
        <p class="life-gallery__intro">A few small scenes, changing slowly.</p>
      </div>
      <button class="kitchen-gallery__close" type="button" aria-label="Close photo wall">×</button>
    </header>
    <div class="kitchen-gallery__stage">
      <div class="kitchen-gallery__photos" aria-live="polite"></div>
      <div class="life-gallery__viewer" hidden>
        <button class="life-gallery__viewer-close" type="button" aria-label="Close enlarged photo">×</button>
        <img src="" alt="">
        <div class="life-gallery__viewer-caption"></div>
      </div>
    </div>
  </div>
</dialog>

<script>
  (function () {
    const galleries = {{ site.data.galleries | jsonify }};

    const dialog = document.getElementById("life-gallery");
    if (!dialog) return;

    const title = dialog.querySelector("#life-gallery-title");
    const intro = dialog.querySelector(".life-gallery__intro");
    const wall = dialog.querySelector(".kitchen-gallery__photos");
    const viewer = dialog.querySelector(".life-gallery__viewer");
    const viewerImage = viewer.querySelector("img");
    const viewerCaption = viewer.querySelector(".life-gallery__viewer-caption");
    const viewerClose = viewer.querySelector(".life-gallery__viewer-close");
    const openButtons = document.querySelectorAll(".life-gallery__open");
    const closeButton = dialog.querySelector(".kitchen-gallery__close");
    const slotCount = 9;
    const swapMs = 2400;
    const fragmentRows = 4;
    const fragmentCols = 4;
    const assetVersion = "20260620";
    const layouts = ["layout-a", "layout-b", "layout-c"];
    const panel = dialog.querySelector(".kitchen-gallery__panel");
    const calm = window.matchMedia("(prefers-reduced-motion: reduce)");
    let pin = null;     // the map pin the open album came out of
    let flight = null;  // the dashboard photo on its way to the wall
    let lifted = null;  // the place on the wall of the photo that is enlarged
    let nextPhoto = slotCount;
    let timer = null;
    let activeGallery = null;

    function photoSrc(photo) {
      return photo.file + "?v=" + assetVersion;
    }

    function shuffledPhotos(photos) {
      const copy = photos.slice();
      for (let index = copy.length - 1; index > 0; index -= 1) {
        const swapIndex = Math.floor(Math.random() * (index + 1));
        const current = copy[index];
        copy[index] = copy[swapIndex];
        copy[swapIndex] = current;
      }
      return copy;
    }

    // Give the photo from the dashboard card the largest place on the wall and keep it there.
    function pinFirstPhoto() {
      const slots = Array.prototype.slice.call(wall.children);
      const area = function (slot) { return slot.offsetWidth * slot.offsetHeight; };
      const first = slots[0];
      const largest = slots.reduce(function (best, slot) { return area(slot) > area(best) ? slot : best; });
      const place = first.className;
      first.className = largest.className;
      largest.className = place;
      first.dataset.pinned = "true";
      return first;
    }

    function canAnimate() {
      return Boolean(panel.animate) && !calm.matches;
    }

    // Let the panel grow out of a map pin, or shrink back into it.
    function zoomPanel(source, opening) {
      const box = panel.getBoundingClientRect();
      const at = source.getBoundingClientRect();
      const origin = (at.left + at.width / 2 - box.left) + "px " + (at.top + at.height / 2 - box.top) + "px";
      const small = { transformOrigin: origin, transform: "scale(0.03)", opacity: 0.3 };
      const full = { transformOrigin: origin, transform: "scale(1)", opacity: 1 };
      return panel.animate(opening ? [small, full] : [full, small], {
        duration: opening ? 620 : 280,
        easing: opening ? "cubic-bezier(0.35, 0.7, 0.2, 1)" : "ease-in",
        fill: opening ? "none" : "forwards"
      });
    }

    function endFlight() {
      if (!flight) return;
      flight.copy.remove();
      flight.slot.classList.remove("is-awaited");
      flight = null;
    }

    // Fly the photo from the dashboard card to its place on the wall.
    function flyPhoto(cover, slot) {
      slot.style.animation = "none";
      const image = slot.querySelector("img");
      const from = cover.getBoundingClientRect();
      const to = image.getBoundingClientRect();
      if (!cover.naturalWidth || !to.width) return;
      image.loading = "eager";
      const scale = Math.min(to.width / cover.naturalWidth, to.height / cover.naturalHeight);
      const width = cover.naturalWidth * scale;
      const height = cover.naturalHeight * scale;
      const copy = cover.cloneNode();
      copy.className = "life-gallery__flight";
      dialog.appendChild(copy);
      slot.classList.add("is-awaited");
      const current = flight = { copy: copy, slot: slot };
      const place = function (left, top, w, h) {
        return { left: left + "px", top: top + "px", width: w + "px", height: h + "px" };
      };
      panel.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 300, easing: "ease-out" });
      copy.animate([
        place(from.left, from.top, from.width, from.height),
        place(to.left + (to.width - width) / 2, to.top + (to.height - height) / 2, width, height)
      ], { duration: 650, easing: "cubic-bezier(0.3, 0.75, 0.2, 1)", fill: "forwards" }).onfinish = function () {
        const land = function () { if (flight === current) endFlight(); };
        if (image.complete) land();
        else image.onload = image.onerror = land;
      };
    }

    function renderPhotos(gallery, firstPhoto) {
      const count = Math.min(gallery.photos.length, slotCount);
      const layout = count < slotCount ? "layout-few" : layouts[Math.floor(Math.random() * layouts.length)];
      const others = shuffledPhotos(gallery.photos).filter(function (photo) { return photo !== firstPhoto; });
      const selectedPhotos = (firstPhoto ? [firstPhoto] : []).concat(others).slice(0, slotCount);
      wall.className = "kitchen-gallery__photos " + layout;
      wall.style.setProperty("--cols", count <= 3 ? count : Math.ceil(count / 2));
      wall.style.setProperty("--cols-narrow", Math.min(count, 2));
      wall.innerHTML = selectedPhotos.map(function (photo, index) {
        return [
          '<figure class="kitchen-photo kitchen-photo--' + index + '" style="--i:' + index + '" data-paused="false" data-photo-index="' + index + '">',
          '<img src="' + photoSrc(photo) + '" alt="' + gallery.altPrefix + ': ' + photo.label + ', ' + photo.location + '" loading="lazy">',
          '<figcaption><span>' + photo.label + '</span><small>' + photo.location + '</small></figcaption>',
          '</figure>'
        ].join("");
      }).join("");
      wall.querySelectorAll(".kitchen-photo").forEach(function (slot) {
        slot.addEventListener("mouseenter", function () {
          slot.dataset.paused = "true";
        });
        slot.addEventListener("mouseleave", function () {
          slot.dataset.paused = "false";
        });
        slot.addEventListener("click", function () {
          openViewer(slot);
        });
      });
      nextPhoto = selectedPhotos.length;
      wall.querySelectorAll(".kitchen-photo").forEach(function (slot, index) {
        slot.dataset.photoIndex = String(gallery.photos.indexOf(selectedPhotos[index]));
      });
      return firstPhoto ? pinFirstPhoto() : null;
    }

    // The photo as it is painted in its frame, without the empty bands beside it.
    function paintedBox(image) {
      const box = image.getBoundingClientRect();
      const scale = Math.min(box.width / image.naturalWidth, box.height / image.naturalHeight);
      const width = image.naturalWidth * scale;
      return {
        left: box.left + (box.width - width) / 2,
        top: box.top + (box.height - image.naturalHeight * scale) / 2,
        width: width
      };
    }

    // The transform that puts the enlarged photo exactly over its place on the wall.
    function wallTransform() {
      const image = lifted && lifted.querySelector("img");
      if (!canAnimate() || !image || !image.naturalWidth || image.src !== viewerImage.src) return null;
      const at = paintedBox(image);
      const to = viewerImage.getBoundingClientRect();
      if (!at.width || !to.width) return null;
      return "translate(" + (at.left - to.left) + "px, " + (at.top - to.top) + "px) scale(" + at.width / to.width + ")";
    }

    function stopViewerAnimations() {
      if (!viewer.getAnimations) return;
      viewer.getAnimations({ subtree: true }).forEach(function (animation) { animation.cancel(); });
    }

    function openViewer(slot) {
      const image = slot.querySelector("img");
      const caption = slot.querySelector("figcaption");
      if (!viewer.hidden) closeViewer();
      stopRotation();
      slot.dataset.paused = "true";
      lifted = slot;
      viewerImage.src = image.src;
      viewerImage.alt = image.alt;
      viewerCaption.innerHTML = caption.innerHTML;
      viewer.hidden = false;
      if (viewerImage.complete) liftPhoto();
      else viewerImage.onload = liftPhoto;
    }

    // Lift the photo off the wall and let it grow into the enlarged view.
    function liftPhoto() {
      viewerImage.onload = null;
      const start = wallTransform();
      if (!start) return;
      lifted.classList.add("is-awaited");
      viewerImage.animate([{ transform: start }, { transform: "none" }],
        { duration: 460, easing: "cubic-bezier(0.25, 0.8, 0.25, 1)" });
      viewer.animate([{ backgroundColor: "rgba(16, 20, 24, 0)" }, {}], { duration: 320, easing: "ease-out" });
      [viewerCaption, viewerClose].forEach(function (part) {
        part.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 220, delay: 240, fill: "backwards" });
      });
    }

    // Put the photo back in its place on the wall, from wherever it is now.
    function returnPhoto() {
      if (viewer.classList.contains("is-leaving")) return;
      const transform = window.getComputedStyle(viewerImage).transform;
      const shade = window.getComputedStyle(viewer).backgroundColor;
      stopViewerAnimations();
      const end = wallTransform();
      if (!end) {
        closeViewer();
        return;
      }
      const timing = { duration: 320, easing: "cubic-bezier(0.4, 0, 0.2, 1)", fill: "forwards" };
      viewer.classList.add("is-leaving");
      viewer.animate([{ backgroundColor: shade }, { backgroundColor: "rgba(16, 20, 24, 0)" }], timing);
      [viewerCaption, viewerClose].forEach(function (part) {
        part.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 120, fill: "forwards" });
      });
      viewerImage.animate([{ transform: transform }, { transform: end }], timing).onfinish = closeViewer;
    }

    function closeViewer() {
      viewer.hidden = true;
      viewer.classList.remove("is-leaving");
      stopViewerAnimations();
      if (lifted) lifted.classList.remove("is-awaited");
      lifted = null;
      viewerImage.onload = null;
      viewerImage.removeAttribute("src");
      wall.querySelectorAll(".kitchen-photo").forEach(function (slot) {
        slot.dataset.paused = "false";
      });
      if (dialog.open) startRotation();
    }

    function preloadPhoto(photo, callback) {
      const preloaded = new Image();
      preloaded.onload = function () {
        callback();
      };
      preloaded.onerror = function () {
        callback();
      };
      preloaded.src = photoSrc(photo);
    }

    function buildFragments(src) {
      const wrapper = document.createElement("div");
      wrapper.className = "kitchen-photo__shards";
      for (let row = 0; row < fragmentRows; row += 1) {
        for (let col = 0; col < fragmentCols; col += 1) {
          const tile = document.createElement("span");
          const x = fragmentCols === 1 ? 0 : (col / (fragmentCols - 1)) * 100;
          const y = fragmentRows === 1 ? 0 : (row / (fragmentRows - 1)) * 100;
          tile.className = "kitchen-photo__tile";
          tile.style.backgroundImage = 'url("' + src + '")';
          tile.style.backgroundPosition = x + "% " + y + "%";
          tile.style.animationDelay = ((row + col) * 0.035 + Math.random() * 0.08) + "s";
          wrapper.appendChild(tile);
        }
      }
      return wrapper;
    }

    function updateSlot(slot, photo, photoIndex, gallery) {
      if (slot.dataset.photoIndex === String(photoIndex)) return;
      slot.dataset.updating = "true";
      preloadPhoto(photo, function () {
        if (slot.dataset.paused === "true") {
          slot.dataset.updating = "false";
          return;
        }
        const image = slot.querySelector("img");
        const caption = slot.querySelector("figcaption");
        const nextSrc = photoSrc(photo);
        const fragments = buildFragments(nextSrc);

        slot.classList.add("is-fragmenting");
        slot.appendChild(fragments);
        window.requestAnimationFrame(function () {
          fragments.classList.add("is-visible");
        });
        window.setTimeout(function () {
          image.src = nextSrc;
          image.alt = gallery.altPrefix + ": " + photo.label + ", " + photo.location;
          caption.innerHTML = "<span>" + photo.label + "</span><small>" + photo.location + "</small>";
          slot.dataset.photoIndex = String(photoIndex);
          fragments.remove();
          slot.classList.remove("is-fragmenting");
          slot.dataset.updating = "false";
        }, 1050);
      });
    }

    function nextPhotoIndexFor(slot, gallery, reservedIndexes) {
      let attempts = 0;
      let photoIndex = nextPhoto % gallery.photos.length;
      while ((slot.dataset.photoIndex === String(photoIndex) || reservedIndexes.indexOf(String(photoIndex)) !== -1) &&
        attempts < gallery.photos.length) {
        nextPhoto += 1;
        photoIndex = nextPhoto % gallery.photos.length;
        attempts += 1;
      }
      nextPhoto += 1;
      return photoIndex;
    }

    function rotatePhotos() {
      if (!activeGallery) return;
      const slots = Array.prototype.slice.call(wall.querySelectorAll(".kitchen-photo"));
      const visibleIndexes = slots.map(function (slot) {
        return slot.dataset.photoIndex;
      });
      const available = slots.filter(function (slot) {
        return slot.dataset.paused !== "true" &&
          slot.dataset.pinned !== "true" &&
          slot.dataset.updating !== "true" &&
          !slot.querySelector(".kitchen-photo__shards");
      });
      if (!available.length) return;
      const shuffledSlots = shuffledPhotos(available);
      const updateCount = Math.min(available.length, 3);
      const reservedIndexes = visibleIndexes.slice();
      for (let index = 0; index < updateCount; index += 1) {
        const slot = shuffledSlots[index];
        const photoIndex = nextPhotoIndexFor(slot, activeGallery, reservedIndexes);
        if (reservedIndexes.indexOf(String(photoIndex)) !== -1) continue;
        reservedIndexes.push(String(photoIndex));
        updateSlot(slot, activeGallery.photos[photoIndex], photoIndex, activeGallery);
      }
    }

    function startRotation() {
      if (timer || !activeGallery || activeGallery.photos.length <= slotCount) return;
      timer = window.setInterval(rotatePhotos, swapMs);
    }

    function stopRotation() {
      if (!timer) return;
      window.clearInterval(timer);
      timer = null;
    }

    function openGallery(gallery, firstPhoto, cover) {
      stopRotation();
      activeGallery = gallery;
      title.textContent = gallery.title;
      intro.textContent = gallery.intro;
      if (typeof dialog.showModal === "function") {
        dialog.showModal();
      } else {
        dialog.setAttribute("open", "");
      }
      const slot = renderPhotos(gallery, firstPhoto);
      if (canAnimate()) {
        if (pin) zoomPanel(pin, true);
        else if (slot) flyPhoto(cover, slot);
      }
      startRotation();
    }

    function hideGallery() {
      if (!pin || !canAnimate()) {
        dialog.close();
      } else if (!dialog.classList.contains("is-leaving")) {
        dialog.classList.add("is-leaving");
        zoomPanel(pin, false).onfinish = function () { dialog.close(); };
      }
    }

    openButtons.forEach(function (button) {
      button.addEventListener("click", function () {
        const gallery = galleries[button.dataset.gallery];
        if (!gallery) return;
        const cover = button.querySelector(".life-card__photos").lastElementChild;
        const name = cover.src.split("/").pop();
        pin = null;
        openGallery(gallery, gallery.photos.find(function (photo) { return photo.file.split("/").pop() === name; }), cover);
      });
    });

    closeButton.addEventListener("click", hideGallery);

    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) hideGallery();
    });

    viewer.addEventListener("click", function (event) {
      if (event.target === viewer) returnPhoto();
    });

    viewerClose.addEventListener("click", returnPhoto);

    dialog.addEventListener("cancel", function (event) {
      // Escape puts the photo back; a second one closes the wall, even while the photo is still on its way.
      if (!viewer.hidden && !viewer.classList.contains("is-leaving")) {
        event.preventDefault();
        returnPhoto();
      } else if (pin && canAnimate()) {
        event.preventDefault();
        hideGallery();
      }
    });

    dialog.addEventListener("close", function () {
      closeViewer();
      stopRotation();
      endFlight();
      dialog.classList.remove("is-leaving");
      if (panel.getAnimations) panel.getAnimations().forEach(function (animation) { animation.cancel(); });
    });

    // Life Dashboard: fade one card at a time to its next cover photo.
    function startCovers() {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      const dashboard = document.querySelector(".life-dashboard__grid");
      const cards = Array.prototype.map.call(openButtons, function (button) {
        return {
          button: button,
          frame: button.querySelector(".life-card__photos"),
          covers: galleries[button.dataset.gallery].photos.filter(function (photo) { return photo.cover; }),
          index: 0
        };
      });
      let turn = 0;
      let visible = false;

      new IntersectionObserver(function (entries) {
        visible = entries[entries.length - 1].isIntersecting;
      }).observe(dashboard);

      window.setInterval(function () {
        if (!visible || document.hidden || dialog.open) return;
        const card = cards[turn];
        turn = (turn + 1) % cards.length;
        if (card.covers.length < 2 || card.button.matches(":hover, :focus-visible")) return;
        card.index = (card.index + 1) % card.covers.length;
        const next = new Image();
        next.alt = "";
        next.className = "is-entering";
        next.onload = function () {
          card.frame.appendChild(next);
          next.getBoundingClientRect();
          next.classList.remove("is-entering");
          window.setTimeout(function () {
            while (card.frame.firstElementChild !== next) card.frame.firstElementChild.remove();
          }, 1400);
        };
        next.src = "/images/galleries/covers/" + card.covers[card.index].file.split("/").pop();
      }, 2500);
    }

    // Footprint map: photos whose location ends with a pin's country open as that country's album.
    function linkMap() {
      const albums = document.querySelector(".connect-map__albums");
      const seen = {};
      const photos = [].concat(galleries.travel.photos, galleries.lens.photos, galleries.run.photos)
        .filter(function (photo) {
          if (seen[photo.file]) return false;
          seen[photo.file] = true;
          return true;
        });

      Array.prototype.map.call(document.querySelectorAll(".connect-map__marker"), function (marker) {
        const country = marker.dataset.label;
        return {
          marker: marker,
          country: country,
          photos: photos.filter(function (photo) { return photo.location.endsWith(country); })
        };
      }).filter(function (album) {
        return album.photos.length;
      }).sort(function (a, b) {
        return b.photos.length - a.photos.length;
      }).forEach(function (album) {
        const total = album.photos.length + (album.photos.length === 1 ? " photo" : " photos");
        const open = function (event) {
          // Out of the pin when it is on screen, otherwise out of the button.
          const at = album.marker.getBoundingClientRect();
          pin = at.bottom > 0 && at.top < window.innerHeight ? album.marker : event.currentTarget;
          openGallery({
            title: album.country,
            intro: total + ". Click one to enlarge.",
            altPrefix: "Photograph",
            photos: album.photos
          });
        };
        album.marker.classList.add("connect-map__marker--album");
        album.marker.dataset.note += " · " + total;
        album.marker.addEventListener("click", open);

        const button = document.createElement("button");
        button.type = "button";
        button.textContent = album.country + " ";
        button.setAttribute("aria-label", album.country + ", " + total);
        button.setAttribute("aria-haspopup", "dialog");
        const number = document.createElement("small");
        number.textContent = album.photos.length;
        button.appendChild(number);
        button.addEventListener("click", open);
        albums.appendChild(button);
        albums.hidden = false;
      });
    }

    startCovers();
    document.addEventListener("DOMContentLoaded", linkMap);
  }());
</script>

<section class="news-board" aria-labelledby="-news">
  <div class="news-board__title-row">
    <h1 id="-news">📣 News</h1>
    <span class="news-board__updated">Updated December 2026</span>
  </div>

  <div class="news-board__featured">
    <article class="news-card news-card--highlight">
      <span class="news-card__tag">Paper Acceptance</span>
      <time datetime="2026-12">2026.12</time>
      <h2>Fourier-Dual Gaussians accepted to ICLR 2027</h2>
      <p><strong>Fourier-Dual Gaussian Representations for 3D Non-Cartesian Parallel MRI Reconstruction</strong> was accepted by <strong>ICLR 2027</strong>. It fits continuous Gaussians directly to raw k-space, with no grid, NUFFT, or rasterization.</p>
      <a href="https://arxiv.org/pdf/2612.26308">Paper</a>
      <a href="https://github.com/JoosenLi/FD-Gauss">Code</a>
      <a href="https://www.youtube.com/watch?v=Wu0EPk1r2b4">Video</a>
    </article>

    <article class="news-card news-card--highlight">
      <span class="news-card__tag">Paper Acceptance</span>
      <time datetime="2026-05">2026.05</time>
      <h2>Submission early accepted to MICCAI 2026</h2>
      <p><strong>DD-INR: Dynamics-Driven Implicit Neural Representation for Accelerated Whole-Brain Functional MRI Reconstruction</strong> was early accepted by <strong>MICCAI 2026</strong> (top 9%).</p>
      <a href="https://papers.miccai.org/miccai-2026/paper/2792_paper.pdf">Paper</a>
      <a href="http://github.com/JoosenLi/DD-INR">Code</a>
    </article>

    {% comment %}
      Events: set data-event-start / data-event-end and wrap the verb in <span data-past="attended">will attend</span>.
      The card is tagged "Upcoming", then "Happening now", and moves to Earlier Updates the day after it ends.
    {% endcomment %}
    <article class="news-card" data-event-start="2026-08-31" data-event-end="2026-09-04">
      <span class="news-card__tag">Workshop</span>
      <time datetime="2026-08">2026.08</time>
      <h2>AIDAS and ADAC Workshops in Cologne</h2>
      <p>I <span data-past="attended">will attend</span> the <strong>AIDAS Workshop</strong> and <strong>ADAC Workshop</strong> in <strong>Cologne</strong> from <strong>August 31–September 4</strong>.</p>
      <a href="https://adac.ornl.gov/19th-adac-symposium-workshop-august-31-september-3-2026/">ADAC workshop</a>
    </article>

  </div>

  <details class="news-board__archive">
    <summary>
      <span>Earlier Updates</span>
      <span>8 items</span>
    </summary>
    <ol class="news-timeline">
      <li>
        <time datetime="2026-07">2026.07</time>
        <span>I attended the <strong>NeuroHack Workshop</strong> at the <strong>University of Washington, Seattle</strong> from <strong>July 12–25</strong>. <a href="https://neurohackademy.org/">[website]</a></span>
      </li>
      <li>
        <time datetime="2026-05">2026.05</time>
        <span>I attended <strong>ISMRM 2026</strong> in <strong>Cape Town</strong> from <strong>May 7–19</strong>. <a href="http://echo.ismrm.org/p/ISMRM2026/452-02-006">[abstract]</a></span>
      </li>
      <li>
        <time datetime="2026-04">2026.04</time>
        <span>My Master’s research on INR for sequential-scanning dual-energy CT imaging was accepted by <strong>IEEE TRPMS</strong> and is available online. <a href="https://ieeexplore.ieee.org/document/11505967">[paper]</a></span>
      </li>
      <li>
        <time datetime="2026-02">2026.02</time>
        <span>Received <strong>Educational Stipend Award</strong>, ISMRM 2026.</span>
      </li>
      <li>
        <time datetime="2026-02">2026.02</time>
        <span>Our work <strong><em>Temporal Attention-Induced Scan-Specific fMRI Reconstruction Meets Time-Varying Trajectories</em></strong> was accepted as a <strong>PowerPitch Oral</strong> at <strong>ISMRM 2026</strong>. <a href="http://echo.ismrm.org/p/ISMRM2026/452-02-006">[abstract]</a></span>
      </li>
      <li>
        <time datetime="2025-09">2025.09</time>
        <span>Joined the <strong>MIND Team at CEA / Inria</strong> as a PhD researcher.</span>
      </li>
      <li>
        <time datetime="2025-05">2025.05</time>
        <span>Presented work on improved <strong>spectral CT reconstruction</strong> at <strong>Fully3D 2025 (Oral)</strong>.</span>
      </li>
      <li>
        <time datetime="2024-05">2024.05</time>
        <span>Presented work on <strong>sequentially-scanning DECT imaging</strong> and received <strong>Best Paper Finalist (Top 2%)</strong> and <strong>Student Travel Grant</strong> at <strong>ISBI 2024</strong>.</span>
      </li>
    </ol>
  </details>
</section>

<script>
  (function () {
    const board = document.querySelector(".news-board");
    const timeline = board.querySelector(".news-timeline");
    const now = new Date();
    const today = [now.getFullYear(), now.getMonth() + 1, now.getDate()].map(function (part) {
      return String(part).padStart(2, "0");
    }).join("-");

    function archive(card) {
      const time = card.querySelector("time");
      const item = document.createElement("li");
      const text = document.createElement("span");
      card.querySelectorAll("[data-past]").forEach(function (verb) {
        verb.replaceWith(verb.dataset.past);
      });
      text.append.apply(text, card.querySelector("p").childNodes);
      card.querySelectorAll(":scope > a").forEach(function (link) {
        link.textContent = "[" + link.textContent + "]";
        text.append(" ", link);
      });
      item.append(time, text);
      const older = Array.prototype.find.call(timeline.children, function (other) {
        return other.querySelector("time").getAttribute("datetime") <= time.getAttribute("datetime");
      });
      timeline.insertBefore(item, older || null);
      card.remove();
    }

    board.querySelectorAll(".news-card[data-event-end]").forEach(function (card) {
      if (today > card.dataset.eventEnd) {
        archive(card);
      } else {
        const tag = card.querySelector(".news-card__tag");
        tag.textContent = (today < card.dataset.eventStart ? "Upcoming · " : "Happening now · ") + tag.textContent;
      }
    });
    board.querySelector(".news-board__archive summary span:last-child").textContent = timeline.children.length + " items";
    Array.prototype.forEach.call(timeline.children, function (item, index) {
      item.style.setProperty("--i", index);
    });

    // Slide the archive open and closed; without this it still opens, just at once.
    const archiveBox = board.querySelector(".news-board__archive");
    const summary = archiveBox.querySelector("summary");
    let slide = null;
    summary.addEventListener("click", function (event) {
      if (!archiveBox.animate || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      event.preventDefault();
      const opening = !archiveBox.open || archiveBox.classList.contains("is-closing");
      const from = archiveBox.offsetHeight;
      if (slide) slide.cancel();
      archiveBox.open = true;
      archiveBox.classList.toggle("is-closing", !opening);
      const borders = archiveBox.offsetHeight - archiveBox.clientHeight;
      const to = opening ? archiveBox.offsetHeight : summary.offsetHeight + borders;
      archiveBox.style.overflow = "hidden";
      slide = archiveBox.animate(
        { height: [from + "px", to + "px"] },
        { duration: opening ? 650 : 320, easing: "cubic-bezier(0.3, 0.7, 0.2, 1)" }
      );
      slide.onfinish = function () {
        slide = null;
        archiveBox.style.overflow = "";
        archiveBox.classList.remove("is-closing");
        if (!opening) archiveBox.open = false;
      };
    });
  }());
</script>

---

# 📝 Publications

### MR Imaging

<div class="publication-feature">
<a class="publication-poster" href="{{ '/images/Fourier-Dual-Gaussian.jpg' | relative_url }}" aria-label="Enlarge the Fourier-Dual Gaussian poster" aria-haspopup="dialog">
  <img src="{{ '/images/Fourier-Dual-Gaussian.jpg' | relative_url }}" alt="Fourier-Dual Gaussian illustrated overview: fitting 3D Gaussians directly to raw k-space for non-Cartesian parallel MRI reconstruction, ICLR 2027." width="1672" height="941" loading="lazy" decoding="async">
</a>
<p class="publication-feature__text">
<strong>Fourier-Dual Gaussian Representations for 3D Non-Cartesian Parallel MRI Reconstruction</strong><br>
<strong>Qiaoxin Li</strong>, Pierre-Antoine Comby, Wenqi Huang, Chaithya Giliyar Radhakrishna, Philippe Ciuciu<br>
<em>ICLR 2027</em><br>
<a href="https://arxiv.org/pdf/2612.26308">[paper]</a> <a href="https://github.com/JoosenLi/FD-Gauss">[code]</a> <a href="https://www.youtube.com/watch?v=Wu0EPk1r2b4" data-video="Wu0EPk1r2b4" aria-haspopup="dialog">[video]</a>
</p>
</div>

<dialog class="publication-player" aria-label="Fourier-Dual Gaussian video">
  <button type="button" class="publication-lightbox__close" aria-label="Close video">&times;</button>
  <div class="publication-player__frame"></div>
</dialog>
<script>
(() => {
  // The YouTube player loads only after a click, so visitors who don't watch load nothing from YouTube.
  const dialog = document.querySelector('.publication-player');
  const frame = dialog.querySelector('.publication-player__frame');
  document.querySelector('.publication-feature [data-video]').addEventListener('click', (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    const player = document.createElement('iframe');
    player.src = `https://www.youtube-nocookie.com/embed/${event.currentTarget.dataset.video}?autoplay=1&rel=0`;
    player.title = 'Fourier-Dual Gaussian video';
    player.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    player.referrerPolicy = 'strict-origin-when-cross-origin';
    player.allowFullscreen = true;
    frame.replaceChildren(player);
    dialog.showModal();
  });
  dialog.querySelector('button').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener('close', () => frame.replaceChildren());
})();
</script>

<div class="publication-feature">
<a class="publication-poster" href="{{ '/images/DD-INR.png' | relative_url }}" aria-label="Enlarge the DD-INR poster" aria-haspopup="dialog">
  <img src="{{ '/images/DD-INR.png' | relative_url }}" alt="DD-INR illustrated overview: dynamics-driven reconstruction for accelerated whole-brain functional MRI, MICCAI 2026." width="1672" height="941" loading="lazy" decoding="async">
</a>
<p class="publication-feature__text">
<strong>DD-INR: Dynamics-Driven Implicit Neural Representation for Accelerated Whole-Brain Functional MRI Reconstruction</strong><br>
<strong>Qiaoxin Li</strong>, Caini Pan, Pierre-Antoine Comby, Chaithya Giliyar Radhakrishna, Philippe Ciuciu<br>
<em>MICCAI 2026</em><br>
<a href="https://papers.miccai.org/miccai-2026/paper/2792_paper.pdf">[Paper]</a> <a href="http://github.com/JoosenLi/DD-INR">[code]</a>
</p>
</div>

<dialog class="publication-lightbox" aria-label="DD-INR poster">
  <button type="button" class="publication-lightbox__close" aria-label="Close poster">&times;</button>
  <img src="{{ '/images/DD-INR.png' | relative_url }}" alt="DD-INR illustrated research overview." loading="lazy">
</dialog>
<script>
(() => {
  const dialog = document.querySelector('.publication-lightbox');
  document.addEventListener('click', (event) => {
    const trigger = event.target.closest('.publication-poster');
    if (!trigger) return;
    event.preventDefault();
    event.stopPropagation(); // the theme's own image viewer would open behind this one
    const thumbnail = trigger.querySelector('img');
    const enlarged = dialog.querySelector('img');
    enlarged.src = trigger.href;
    enlarged.alt = thumbnail.alt;
    dialog.setAttribute('aria-label', thumbnail.alt);
    dialog.showModal();
    // Grow out of the thumbnail while the picture comes into focus (see poster-focus in _page.scss).
    const from = thumbnail.getBoundingClientRect();
    const to = enlarged.getBoundingClientRect();
    if (!dialog.animate || !to.width || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const frame = dialog.getBoundingClientRect();
    dialog.animate([{
      transformOrigin: `${to.left - frame.left}px ${to.top - frame.top}px`,
      transform: `translate(${from.left - to.left}px, ${from.top - to.top}px) scale(${from.width / to.width})`,
      backgroundColor: 'transparent',
    }, {
      offset: 0.4,
      backgroundColor: 'transparent',
    }, {
      transformOrigin: `${to.left - frame.left}px ${to.top - frame.top}px`,
      transform: 'none',
      backgroundColor: getComputedStyle(dialog).backgroundColor,
    }], { duration: 500, easing: 'cubic-bezier(0.25, 0.8, 0.25, 1)' });
  }, true);
  dialog.querySelector('button').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog) dialog.close();
  });
})();
</script>

**Continuous Representation Before Reconstruction: An Analytical Framework for 3D Parallel MRI Simulation**  
**Qiaoxin Li**, Pierre-Antoine Comby, Chaithya Giliyar Radhakrishna, Philippe Ciuciu  
*arXiv preprint, 2026* [[paper]](https://arxiv.org/pdf/2612.26304)

**Temporal Attention-Induced Scan-Specific fMRI Reconstruction Meets Time-Varying Trajectories**  
**Qiaoxin Li**, Caini Pan, Pierre-Antoine Comby, Chaithya Giliyar Radhakrishna, Philippe Ciuciu  
*ISMRM 2026 – PowerPitch Oral* [[abstract]](http://echo.ismrm.org/p/ISMRM2026/452-02-006)

---

### CT Imaging

**Sequential-Scanning Dual-Energy CT Imaging Using High Temporal Resolution Image Reconstruction and Error-Compensated Material Basis Image Generation**  
**Qiaoxin Li**, Dong Liang, Yinsheng Li  
*Fully3D 2025 – Oral*

<div class="publication-feature">
<a class="publication-poster" href="{{ '/images/ACCELERATION.png' | relative_url }}" aria-label="Enlarge the ACCELERATION poster" aria-haspopup="dialog">
  <img src="{{ '/images/ACCELERATION.png' | relative_url }}" alt="ACCELERATION illustrated overview of sequential-scanning dual-energy CT reconstruction and material basis generation." width="1672" height="941" loading="lazy" decoding="async">
</a>
<p class="publication-feature__text">
<strong>ACCELERATION: Sequential-scanning Dual-Energy Computed Tomography Imaging Using High Temporal Image Reconstruction and Temporal Extrapolation</strong><br>
<strong>Qiaoxin Li</strong>, Dong Liang, Yinsheng Li<br>
<em>ISBI 2024 – Best Paper Finalist (Top 2%)</em><br>
<a href="https://ieeexplore.ieee.org/document/10635705">[paper]</a>
</p>
</div>

**Sequential-Scanning Dual-Energy CT Imaging Using High Temporal Resolution Image Reconstruction and Error-Compensated Material Basis Image Generation**  
**Qiaoxin Li**, Ruifeng Chen, Peng Wang, Guotao Quan, Yanfeng Du, Dong Liang, Yinsheng Li  
*IEEE TRPMS*  
[[paper]](https://ieeexplore.ieee.org/document/11505967)

---

# 🏆 Honors and Awards

- **2026** — Educational Stipend Award, **ISMRM 2026**, Cape Town  
- **2024** — Best Paper Finalist (Top 2%), **ISBI 2024**, Athens  
- **2024** — Student Travel Grant, **ISBI 2024**, Athens  
- **2024** — Oral Academic Presentation Second Prize, **China BME Conference**, Shenzhen  
- **2021** — Second Prize, **National College Mathematics Competition**, Chinese Mathematical Society  
- **2020** — Second Place, **World Artificial Intelligence Innovation Application Competition**, Zhengzhou

---

# 🎓 Educations

**PhD in Medical Imaging**  
Université Paris-Saclay, Saclay, France  
*2025 – Present*

Thesis:  
*Deep Learning for High-Resolution 11.7 Tesla Functional Brain MRI Reconstruction*

---

**M.Eng in Computer Science**  
University of Chinese Academy of Sciences  
<!-- Shenzhen Institutes of Advanced Technology, Chinese Academy of Sciences   -->
*2022 – 2025*

Thesis:  
*High Temporal Resolution CT Imaging Using Deep Learning Methods*

---

**B.Sc. in Computational Mathematics**  
Henan University  
*2018 – 2022*

Thesis:  
*A Variational Model for Removing Concentric Ring Artifacts from CT Images*

---

<section class="connect-map" aria-labelledby="connect-map-title">
  <div class="connect-map__header">
    <h2 id="connect-map-title">Looking forward to our connection 🌍</h2>
  </div>
  <div class="connect-map__legend" aria-label="Map legend">
    <span><i class="connect-map__dot connect-map__dot--home"></i>Home / lived</span>
    <span><i class="connect-map__dot connect-map__dot--work"></i>Study / work</span>
    <span><i class="connect-map__dot connect-map__dot--visited"></i>Visited</span>
    <span><i class="connect-map__dot connect-map__dot--upcoming"></i>Upcoming visit</span>
  </div>
  <div class="connect-map__canvas" role="img" aria-label="World map showing visited and upcoming connection locations">
    <img src="/images/global_map.png" alt="Hand-drawn world map">

    <span class="connect-map__marker connect-map__marker--home" style="--x: 78.0%; --y: 37.5%;" data-label="China" data-note="born / lived"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 59.6%; --y: 51.8%;" data-label="United Arab Emirates" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 58.8%; --y: 50.9%;" data-label="Qatar" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--work" style="--x: 45.5%; --y: 38.4%;" data-label="France" data-note="study / work"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 52.8%; --y: 42.0%;" data-label="Greece" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 47.2%; --y: 35.6%;" data-label="Netherlands" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 50.5%; --y: 36.6%;" data-label="Germany" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 49.0%; --y: 40.5%;" data-label="Italy" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 43.9%; --y: 43.1%;" data-label="Spain" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 48.0%; --y: 46.3%;" data-label="Tunisia" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 51.2%; --y: 76.5%;" data-label="South Africa" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 13.2%; --y: 30.4%;" data-label="United States" data-note="visited"></span>
  </div>
  <div class="connect-map__albums" role="group" aria-label="Photo albums by country" hidden>
    <span>Open a photo album:</span>
  </div>
</section>

<span class='anchor' id='blog'></span>

<!-- # ✏️ Blog

I occasionally write about:

- 🧠deep learning in medical imaging
- 📷 Photography
- 🍳 Cooking
- ✈️ Travel

Posts will appear here soon. -->
