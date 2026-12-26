/* =========================================================
   TRIVIAL — collegamento tra lo schermo grande e i telefoni.

   GitHub Pages serve solo file statici, quindi le stanze passano
   da PeerJS (https://peerjs.com):
     · il server pubblico gratuito di PeerJS fa solo da "centralino"
       (scambia gli indirizzi tra i dispositivi, nessun account);
     · poi schermo e telefoni parlano direttamente in WebRTC
       (DataChannel), senza un nostro backend.

   Lo schermo grande (trivial.html) è l'unico arbitro: tiene domande,
   tempo, voti e punteggi. I telefoni (trivial-play.html) mandano solo
   "hello", "team", "vote" e "ping" e ricevono lo stato già pronto.
   Un voto per squadra: lo schermo accetta il primo e ignora gli altri.

   Messaggi telefono → schermo
     { t:"hello", pid, name }   pid = id fisso salvato sul telefono
     { t:"team", team, name }   scelta della squadra
     { t:"vote", qi, opt }      opt = posizione 0..3 sullo schermo
     { t:"ping" }               ogni 4 s: chi tace da 15 s è offline
   Messaggi schermo → telefono
     { t:"state", phase, room, teams, me, q?, remain?, myVote?, result? }
   ========================================================= */
(function(){
  var PEER_SRC = "https://cdn.jsdelivr.net/npm/peerjs@1.5.4/dist/peerjs.min.js";
  var QR_SRC = "https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.js";
  var PREFIX = "homegames-trivial-v1-";
  var ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";  // niente 0/O e 1/I
  var PUBLIC_BASE = "https://petta95.github.io/HomeGames/party-games/";
  var PLAY_PAGE = "trivial-play.html";
  // altri giochi (es. Indovina Chi) usano lo stesso modulo con prefisso e pagina telefono propri
  function configure(c){
    if (c && c.prefix) PREFIX = c.prefix;
    if (c && c.play) PLAY_PAGE = c.play;
  }

  var loading = {};
  function loadScript(src){
    if (!loading[src]){
      loading[src] = new Promise(function(resolve, reject){
        var s = document.createElement("script");
        s.src = src; s.async = true;
        s.onload = resolve;
        s.onerror = function(){ delete loading[src]; s.remove(); reject(new Error("load " + src)); };
        document.head.appendChild(s);
      });
    }
    return loading[src];
  }
  function newCode(){
    var c = "";
    for (var i = 0; i < 4; i++) c += ALPHABET[Math.floor(Math.random() * ALPHABET.length)];
    return c;
  }
  function cleanCode(c){ return String(c || "").toUpperCase().replace(/[^A-Z0-9]/g, "").slice(0, 4); }
  function joinUrl(code){
    // aperto da file:// i telefoni non possono raggiungere il PC: si usa il sito pubblicato
    var base = location.protocol === "file:" ? PUBLIC_BASE + PLAY_PAGE : new URL(PLAY_PAGE, location.href).href;
    return base + "?r=" + code;
  }
  function qrSvg(text){
    return loadScript(QR_SRC).then(function(){
      var q = window.qrcode(0, "M");
      q.addData(text); q.make();
      return q.createSvgTag({ cellSize: 6, margin: 2, scalable: true });
    }).catch(function(){ return ""; });
  }

  /* ---------------- SCHERMO GRANDE (host) ---------------- */
  var peer = null, roomCode = "", opts = null, players = new Map(), aliveTimer = null, closed = true;

  function openRoom(o){
    closeRoom();
    opts = o; closed = false;
    loadScript(PEER_SRC).then(function(){ create(0); })
      .catch(function(){ o.onError("Non riesco a caricare il collegamento (PeerJS): serve internet."); });
  }
  function create(attempt){
    if (closed) return;
    // o.code: si prova a riaprire la stessa stanza (i telefoni si ricollegano da soli)
    var wanted = opts.code && attempt < 5 ? cleanCode(opts.code) : "";
    var code = wanted.length === 4 ? wanted : newCode();
    var p = new window.Peer(PREFIX + code, { debug: 0 });
    peer = p;
    p.on("open", function(){ if (closed || peer !== p) return; roomCode = code; opts.onReady(code); });
    p.on("connection", attach);
    p.on("disconnected", function(){
      if (closed || peer !== p || p.destroyed) return;
      opts.onError("Collegamento al server perso, riprovo…");
      setTimeout(function(){ if (!closed && peer === p && !p.destroyed && p.disconnected) p.reconnect(); }, 1500);
    });
    p.on("error", function(err){
      if (closed || peer !== p) return;
      if (err.type === "unavailable-id" && attempt < 10){
        p.destroy();
        // il codice voluto può essere ancora occupato dalla pagina appena chiusa: si riprova tra poco
        if (wanted) setTimeout(function(){ create(attempt + 1); }, 1200); else create(attempt + 1);
        return;
      }
      if (err.type === "peer-unavailable") return;
      if (/network|server-error|socket/.test(err.type)){ opts.onError("Server di collegamento non raggiungibile: controlla internet."); return; }
      opts.onError("Errore di collegamento (" + err.type + ")");
    });
    clearInterval(aliveTimer);
    aliveTimer = setInterval(checkAlive, 3000);
  }
  function attach(conn){
    var player = null;
    conn.on("data", function(msg){
      if (typeof msg === "string"){ try { msg = JSON.parse(msg); } catch(e){ return; } }
      if (!msg || typeof msg !== "object" || closed) return;
      if (msg.t === "hello"){
        var pid = String(msg.pid || conn.peer).slice(0, 48);
        player = players.get(pid);
        if (!player){ player = { pid: pid, name: "", team: null }; players.set(pid, player); }
        if (player.conn && player.conn !== conn){ try { player.conn.close(); } catch(e){} }
        player.conn = conn; player.online = true; player.seen = Date.now();
        if (typeof msg.name === "string" && msg.name.trim()) player.name = msg.name.trim().slice(0, 18);
        opts.onPlayers();
        sendState(player);
        return;
      }
      if (!player || player.conn !== conn) return;
      player.seen = Date.now();
      if (!player.online){ player.online = true; opts.onPlayers(); }
      if (msg.t === "ping") return;
      opts.onMessage(player, msg);
    });
    conn.on("close", function(){
      if (player && player.conn === conn){ player.conn = null; player.online = false; opts.onPlayers(); }
    });
    conn.on("error", function(){});
  }
  function checkAlive(){
    var changed = false, now = Date.now();
    players.forEach(function(p){ if (p.online && now - p.seen > 15000){ p.online = false; changed = true; } });
    if (changed) opts.onPlayers();
  }
  function sendState(p){
    if (!p.conn || !p.conn.open || !opts) return;
    try { p.conn.send(opts.stateFor(p)); } catch(e){}
  }
  function closeRoom(){
    closed = true;
    clearInterval(aliveTimer);
    players.forEach(function(p){ try { p.conn && p.conn.close(); } catch(e){} });
    players = new Map();
    if (peer){ try { peer.destroy(); } catch(e){} }
    peer = null; roomCode = "";
  }

  /* ---------------- TELEFONO (client) ---------------- */
  function client(o){
    var cpeer = null, conn = null, stopped = false, retryT = null, pingT = null, openT = null;
    function status(text, cls){ o.onStatus(text, cls || ""); }
    function schedule(ms){ clearTimeout(retryT); retryT = setTimeout(connect, ms || 2500); }
    function connect(){
      if (stopped) return;
      if (!window.Peer){
        loadScript(PEER_SRC).then(connect).catch(function(){ status("Non riesco a caricare il collegamento: serve internet.", "ko"); schedule(5000); });
        return;
      }
      if (!cpeer || cpeer.destroyed){
        cpeer = new window.Peer({ debug: 0 });
        cpeer.on("open", dial);
        cpeer.on("disconnected", function(){ if (!stopped) setTimeout(function(){ if (cpeer && !cpeer.destroyed && cpeer.disconnected) cpeer.reconnect(); }, 1000); });
        cpeer.on("error", function(err){
          if (stopped) return;
          if (err.type === "peer-unavailable"){
            status("Stanza " + o.code + " non trovata: controlla il codice sullo schermo.", "ko");
            if (o.onNotFound) o.onNotFound();
            schedule(5000); return;
          }
          status("Problema di rete, riprovo…", "ko");
          if (/network|server-error|socket/.test(err.type)){ try { cpeer.destroy(); } catch(e){} cpeer = null; }
          schedule();
        });
        status("Mi collego…", "");
      } else if (cpeer.open) dial();
      else if (cpeer.disconnected) cpeer.reconnect();
    }
    function dial(){
      if (stopped || (conn && conn.open)) return;
      status("Entro nella stanza " + o.code + "…", "");
      var c = cpeer.connect(PREFIX + o.code, { reliable: true });
      conn = c;
      clearTimeout(openT);
      openT = setTimeout(function(){ if (conn === c && !c.open){ try { c.close(); } catch(e){} conn = null; schedule(500); } }, 10000);
      c.on("open", function(){
        clearTimeout(openT);
        status("", "ok");
        c.send({ t: "hello", pid: o.pid, name: o.name });
        clearInterval(pingT);
        pingT = setInterval(function(){ if (c.open) c.send({ t: "ping" }); }, 4000);
      });
      c.on("data", function(msg){ if (msg && msg.t === "state") o.onState(msg); });
      c.on("close", function(){
        if (conn !== c) return;
        conn = null; clearInterval(pingT);
        if (!stopped){ status("Collegamento perso, mi ricollego…", "ko"); schedule(1500); }
      });
      c.on("error", function(){});
    }
    document.addEventListener("visibilitychange", function(){
      if (document.visibilityState === "visible" && !stopped && !(conn && conn.open)) connect();
    });
    connect();
    return {
      send: function(m){ if (conn && conn.open){ conn.send(m); return true; } return false; },
      setName: function(n){ o.name = n; },
      stop: function(){ stopped = true; clearInterval(pingT); clearTimeout(retryT); clearTimeout(openT); try { cpeer && cpeer.destroy(); } catch(e){} }
    };
  }

  window.TrivialNet = {
    configure: configure,
    openRoom: openRoom,
    closeRoom: closeRoom,
    code: function(){ return roomCode; },
    players: function(){ return Array.from(players.values()); },
    sendState: sendState,
    broadcast: function(){ players.forEach(sendState); },
    joinUrl: joinUrl,
    qrSvg: qrSvg,
    cleanCode: cleanCode,
    client: client
  };
})();
