/* =========================================================
   STRUMENTI CONDIVISI DA TUTTI I GIOCHI
   ⛶  Schermo intero (si nasconde se il browser non lo supporta,
       es. Safari su iPhone)
   📺 Modalità TV: ingrandisce tutta la pagina per la proiezione.
       Livelli: normale → TV (125%) → TV+ (150%). La scelta resta
       salvata e vale per tutti i giochi.
   ========================================================= */
(function(){
  var KEY = "homeGamesTvZoom";
  var LEVELS = [1, 1.25, 1.5];
  var LABELS = ["📺 TV", "📺 TV 125%", "📺 TV 150%"];

  var css = document.createElement("style");
  css.textContent =
    ".hg-tools{ position:fixed; left:12px; bottom:12px; z-index:99998; display:flex; gap:6px; font-family:'Poppins',sans-serif; }" +
    ".hg-tools button{ height:32px; min-width:32px; padding:0 10px; border-radius:999px; cursor:pointer;" +
    "  font:700 0.75rem 'Poppins',sans-serif; color:rgba(255,255,255,0.8); background:rgba(8,10,20,0.78);" +
    "  border:1px solid rgba(255,255,255,0.16); backdrop-filter:blur(10px); -webkit-backdrop-filter:blur(10px);" +
    "  opacity:0.55; transition:opacity .2s ease, border-color .2s ease; }" +
    ".hg-tools:hover button, .hg-tools button:focus-visible{ opacity:1; }" +
    ".hg-tools button:hover{ border-color:rgba(255,255,255,0.45); color:#fff; }" +
    ".hg-tools button.on{ opacity:1; color:#06090f; background:#ffc247; border-color:#ffc247; }" +
    ".hg-tools .hg-fs{ font-size:1rem; padding:0 8px; }" +
    "@media (max-width:560px){ .hg-tools{ left:8px; bottom:8px; } .hg-tools .hg-tv{ display:none; } }";
  document.head.appendChild(css);

  function level(){ var n = Number(localStorage.getItem(KEY)); return LEVELS[n] ? n : 0; }
  function applyZoom(){
    var z = LEVELS[level()];
    document.documentElement.style.zoom = z === 1 ? "" : String(z);
    // le pagine "a schermo intero" dividono la loro altezza per questo valore
    document.documentElement.style.setProperty("--hg-zoom", String(z));
  }
  applyZoom();

  function fsElement(){ return document.fullscreenElement || document.webkitFullscreenElement; }
  function canFs(){
    var el = document.documentElement;
    return !!(el.requestFullscreen || el.webkitRequestFullscreen);
  }
  function toggleFs(){
    if (fsElement()){
      (document.exitFullscreen || document.webkitExitFullscreen).call(document);
    } else {
      var el = document.documentElement;
      var p = (el.requestFullscreen || el.webkitRequestFullscreen).call(el);
      if (p && p.catch) p.catch(function(){});
    }
  }

  function build(){
    var box = document.createElement("div");
    box.className = "hg-tools";
    box.innerHTML =
      (canFs() ? '<button type="button" class="hg-fs" title="Schermo intero">⛶</button>' : "") +
      '<button type="button" class="hg-tv" title="Modalità TV: ingrandisce la pagina per la proiezione"></button>';
    document.body.appendChild(box);
    var fs = box.querySelector(".hg-fs"), tv = box.querySelector(".hg-tv");
    function sync(){
      if (fs){ fs.classList.toggle("on", !!fsElement()); fs.title = fsElement() ? "Esci da schermo intero" : "Schermo intero"; }
      tv.textContent = LABELS[level()];
      tv.classList.toggle("on", level() > 0);
    }
    if (fs) fs.addEventListener("click", function(){ toggleFs(); fs.blur(); });
    tv.addEventListener("click", function(){
      localStorage.setItem(KEY, String((level() + 1) % LEVELS.length));
      applyZoom(); sync(); tv.blur();
      window.dispatchEvent(new Event("resize"));
    });
    document.addEventListener("fullscreenchange", sync);
    document.addEventListener("webkitfullscreenchange", sync);
    window.addEventListener("storage", function(e){ if (e.key === KEY){ applyZoom(); sync(); } });
    sync();
  }
  if (document.body) build(); else document.addEventListener("DOMContentLoaded", build);
})();
