/* =========================================================
   ELENCO GIOCHI CONDIVISO
   Usato da: index.html (conteggio giochi nei box), menu.html
   (card, filtri, durata/giocatori) e arbitro.html (regole veloci).
   Per aggiungere un gioco basta aggiungere un oggetto qui.

   collection: "party"  → menu Party Games
               "drink"  → menu Drinking Games (menu.html?c=drink)
   tags (solo party): "musica" | "visivi" | "classifiche" | "riflessi" | "party"
   ========================================================= */
(function(){
  const G = (color) => ({ color, soft: hexA(color, 0.16), glow: hexA(color, 0.5) });
  function hexA(hex, a){
    const n = parseInt(hex.slice(1), 16);
    return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a})`;
  }

  window.GAME_TAGS = [
    { id: "musica",      label: "🎵 Musica" },
    { id: "visivi",      label: "👁️ Quiz visivi" },
    { id: "classifiche", label: "📊 Classifiche" },
    { id: "riflessi",    label: "⚡ Riflessi" },
    { id: "party",       label: "🎉 Party" }
  ];

  window.ALL_GAMES = [
    /* ===================== PARTY GAMES ===================== */
    {
      collection: "party", tags: ["party"], time: "20–30 min", players: "1+ coppie",
      icon: "💞", title: "Chi Si Conosce Meglio", badge: "🔵 Coppie & Amici", ...G("#4dd9ff"),
      desc: "Sfida a coppie (innamorate o amici) per scoprire chi conosce davvero l'altro: oltre 200 domande su gusti, ricordi e sogni, più 58 round \"Chi dei due…\". Un punto per ogni risposta indovinata!",
      link: "coppie.html",
      rules: ["Uno dei due risponde in segreto, l'altro prova a indovinare la sua risposta.", "Risposta indovinata = 1 punto, poi i ruoli si invertono.", "Nei round \"Chi dei due…\" indicate entrambi la persona nello stesso momento: se coincidete, punto!"]
    },
    {
      collection: "party", tags: ["riflessi"], time: "10–20 min", players: "3+ giocatori",
      icon: "🔥", title: "Fire Down", badge: "🟢 Categorie a Raffica", ...G("#00e676"),
      desc: "Categoria a schermo, timer da 10, 15 o 20 secondi e giocatori eliminati uno a uno. Oltre 300 categorie (220 normali e 82 difficili): chi resta per ultimo vince!",
      link: "fire-down.html",
      rules: ["A turno ognuno dice un elemento della categoria prima che scada il timer.", "Chi sbaglia, ripete o va fuori tempo è eliminato.", "L'ultimo rimasto vince la manche."]
    },
    {
      collection: "party", tags: ["riflessi"], time: "15–25 min", players: "2+ squadre",
      icon: "🔤", title: "Nomi Cose Città Speed", badge: "🟡 Squadra vs Squadra", ...G("#ffd600"),
      desc: "Estrai una lettera e rispondi per primo sull'argomento mostrato (130 argomenti): la prima squadra che arriva a 25 punti vince.",
      link: "nomi-cose-citta.html",
      rules: ["Si estrae una lettera e appare un argomento.", "La prima squadra che dice una risposta valida con quella lettera prende il punto.", "Vince chi arriva per primo a 25 punti."]
    },
    {
      collection: "party", tags: ["classifiche"], time: "15–30 min", players: "2+ squadre",
      icon: "🔀", title: "Ordina", badge: "🟣 Metti in Fila", ...G("#d500f9"),
      desc: "51 categorie da rimettere in ordine secondo la regola mostrata (dal più letale al meno letale, dal più caro al più economico…). Chi indovina l'ordine esatto guadagna il punto!",
      link: "ordina.html",
      rules: ["Appare una regola (es. dal più caro al più economico) e una serie di elementi.", "Ogni squadra trascina gli elementi nell'ordine che crede giusto.", "Si verifica: ordine esatto = punto."]
    },
    {
      collection: "party", tags: ["classifiche"], time: "20–30 min", players: "2+ squadre",
      icon: "🏆", title: "Family Feud", badge: "🟡 Family Feud Style", ...G("#ffb703"),
      desc: "95 categorie con una Top 10 nascosta: Petta digita le risposte a turno per ogni squadra, indovina gli elementi della classifica e scopri le caselle prima degli avversari!",
      link: "top10.html",
      rules: ["A turno ogni squadra dice un elemento che pensa sia nella Top 10.", "Se c'è, la casella si scopre e la squadra prende i punti.", "Vince chi scopre più caselle (o fa più punti) a fine categoria."]
    },
    {
      collection: "party", tags: ["party"], time: "10–20 min", players: "2 sfidanti",
      icon: "🌡️", title: "Numero Esatto", badge: "🔴🔵 Indovina il Numero", ...G("#ff4757"),
      desc: "102 domande con una risposta numerica reale (anni, percentuali, misure…): a turno i due sfidanti dicono un numero e il termostato si stringe con ogni \"più alto\" o \"più basso\". Chi centra il numero esatto prende il punto.",
      link: "thermostat.html",
      rules: ["Appare una domanda con risposta numerica e il range possibile.", "A turno ogni sfidante dice un numero: lo schermo risponde PIÙ ALTO o PIÙ BASSO.", "Chi indovina il numero esatto vince il round."]
    },
    {
      collection: "party", tags: ["classifiche", "musica"], time: "15–20 min", players: "2+ giocatori",
      icon: "🏆", title: "Il Picco", badge: "🟡 A Turni", ...G("#ffd60a"),
      desc: "150 soggetti: a turni indovinate il film con il voto IMDb più alto di un attore, la canzone più ascoltata su Spotify di un artista o l'episodio migliore di una serie TV. Chi ci arriva guadagna un punto.",
      link: "il-picco.html",
      rules: ["Appare un attore, un artista o una serie TV.", "A turno si prova a indovinare il suo \"picco\" (film, canzone o episodio migliore).", "Chi lo indovina prende il punto."]
    },
    {
      collection: "party", tags: ["visivi"], time: "15–25 min", players: "2+ squadre",
      icon: "🎯", title: "Skill Test", badge: "🟣 Trova l'Immagine", ...G("#8b5cf6"),
      desc: "54 categorie con una griglia di 15 foto e un elemento da trovare a turno: pesci, formaggi, fiori, tagli di carne, cocktail, bandiere difficili e mappe mute di stati USA e regioni. Chi indovina per primo guadagna un punto.",
      link: "skill-test.html",
      rules: ["Appare il nome di un elemento e una griglia di 15 foto.", "A turno ogni squadra tocca la foto che crede giusta.", "Chi la trova prende il punto."]
    },
    {
      collection: "party", tags: ["party"], time: "20–30 min", players: "2 giocatori",
      icon: "🔨", title: "Battaglia all'Asta", badge: "🔵🟣 2 Giocatori · Aste a Punti", ...G("#22d3ee"),
      desc: "Due giocatori, 20€ a testa e 64 categorie: rilancia ad alta voce e aggiudicati i 5 pezzi migliori. Ogni acquisto compare come polaroid nella tua scena, e alla fine si vota la squadra migliore.",
      link: "battaglia-asta.html",
      rules: ["Ognuno ha 20€ per comprare 5 elementi della categoria scelta.", "Si rilancia a voce: chi offre di più si aggiudica l'elemento, che compare come polaroid nella sua scena.", "A fine asta si confrontano le due squadre e si vota la migliore."]
    },
    {
      collection: "party", tags: ["musica"], time: "15–30 min", players: "2+ squadre",
      icon: "🎤", title: "Sarabanda", badge: "🩷 Musica & Squadre", ...G("#ff2e88"),
      desc: "Snippet di 15 secondi da oltre 500 canzoni: 359 successi di ogni epoca e genere più 171 colonne sonore di film, serie TV, Disney e anime. Titolo e Artista valgono 2 punti, solo uno dei due 1 punto.",
      link: "sarabanda.html",
      rules: ["Parte uno snippet di 15 secondi.", "La prima squadra che prenota dice titolo e artista.", "Entrambi giusti = 2 punti, solo uno dei due = 1 punto."]
    },
    {
      collection: "party", tags: ["riflessi"], time: "15–20 min", players: "2+ squadre",
      icon: "🔗", title: "La Ghigliottina", badge: "🟡 Parole & Squadre", ...G("#ffb300"),
      desc: "Come nel finale de L'Eredità: 144 ghigliottine, 5 parole e 40 secondi per trovare quella che le collega tutte. Ogni squadra scrive la sua risposta: +1 a chi indovina.",
      link: "ghigliottina.html",
      rules: ["Compaiono 5 parole una alla volta.", "Entro 40 secondi ogni squadra scrive la parola che le collega tutte.", "Risposta giusta = +1."]
    },
    {
      collection: "party", tags: ["riflessi"], time: "20–30 min", players: "2 squadre",
      icon: "⚔️", title: "Duello Lampo", badge: "🔵 Sfide a Raffica", ...G("#00e5ff"),
      desc: "18 tipi di sfida a raffica: indovinelli, logica, sequenze, calcolo lampo, anagrammi, cronometro cieco, memoria, Simon, riflessi, stima, film dalle emoji, proverbi, bandiere lampo e prove fisiche dal vivo. Ogni sfida vale un punto.",
      link: "duello-lampo.html",
      rules: ["Appare una sfida a caso tra 18 tipi diversi.", "Le squadre la affrontano insieme o a turno.", "Il punto va a una squadra, a entrambe o a nessuna."]
    },
    {
      collection: "party", tags: ["classifiche"], time: "20–30 min", players: "2+ squadre",
      icon: "📈", title: "La Stecca", badge: "🟢 Chi Somma di Più", ...G("#00f5a0"),
      desc: "20 categorie, 5 elementi a manche e una risposta a testa: abitanti, follower Instagram, stream Spotify, voti IMDb, fiumi, stadi, calorie e molto altro. I valori si sommano e chi arriva più in alto vince la manche! Con pannello Master per correggere i valori.",
      link: "la-stecca.html",
      rules: ["Si sceglie una categoria (es. follower Instagram).", "A turno ogni squadra dice un elemento: il suo valore si somma al totale.", "Dopo 5 elementi vince chi ha il totale più alto."]
    },
    {
      collection: "party", tags: ["classifiche"], time: "15–25 min", players: "2+ squadre",
      icon: "🕵️", title: "L'Intruso", badge: "🟠 One Last Standing", ...G("#ff7a45"),
      desc: "128 domande tra record e logica, ognuna con 10 card coperte: a turno ogni squadra ne gira una. Verde se è salva, rossa se è l'intruso: chi lo trova perde il round e tutte le altre squadre prendono +1.",
      link: "intruso.html",
      rules: ["Appare una domanda (es. \"il più giovane\") e 10 card coperte.", "A turno ogni squadra gira una card: verde è salva.", "Chi gira l'intruso (rossa) perde: tutte le altre prendono +1."]
    },
    {
      collection: "party", tags: ["classifiche", "visivi"], time: "20–30 min", players: "2+ squadre",
      icon: "💀", title: "Deathmatch", badge: "🔴 Classifica Nascosta", ...G("#ff3b5c"),
      desc: "56 categorie con 12 tessere fotografiche e una classifica nascosta: a turno ogni squadra ne sceglie una e scopre la sua posizione. Il 1° posto vale 12 punti, il 12° solo 1.",
      link: "deathmatch.html",
      rules: ["12 tessere con foto, ognuna ha una posizione segreta in classifica.", "A turno ogni squadra sceglie una tessera e ne scopre la posizione.", "1° posto = 12 punti, 12° = 1 punto: i punti si sommano."]
    },
    {
      collection: "party", tags: ["visivi"], time: "15–20 min", players: "2+ squadre",
      icon: "🎨", title: "Colore Esatto", badge: "🟡 Occhio ai Dettagli", ...G("#ffc83d"),
      desc: "101 personaggi famosi con una parte in grigio (capelli, maglia, scarpe…) e 9 colori: tocca un colore per vederlo addosso al personaggio, poi conferma. Giusto = +1, sbagliato = il turno passa alla squadra seguente.",
      link: "colore-esatto.html",
      rules: ["Appare un personaggio con un dettaglio in grigio.", "La squadra di turno prova i colori e ne conferma uno.", "Giusto = +1, sbagliato = turno alla squadra successiva."]
    },

    {
      collection: "party", tags: ["visivi"], time: "15–30 min", players: "2+ squadre",
      icon: "📸", title: "Indovina Chi", badge: "🟢 Foto a Raffica", ...G("#4ade80"),
      desc: "Oltre 1200 foto in otto categorie (Celebrità e personaggi storici, Film e Serie, Città, Animali, Cibo dal Mondo, Bandiere, Loghi e Marchi, Celebrità da Bambini), una alla volta: la prima squadra che dice il nome giusto prende il punto. Anche in modalità Kahoot: si prenota il turno dal telefono.",
      link: "indovina-chi.html",
      rules: ["Si sceglie una categoria e appare una foto.", "La prima squadra che dice la risposta giusta prende il punto (+1).", "In Città e Cibo dal Mondo i punti sono due: +1 per il nome e +1 per lo stato.", "Tocca la foto (o premi Z) per ingrandirla a tutto schermo.", "Le foto già viste non tornano finché la categoria non è finita.", "Modalità Kahoot (facoltativa): ognuno entra col telefono, il primo che preme PRENOTA risponde a voce. Se sbaglia, il master preme Sbagliato e possono prenotare le altre squadre."]
    },
    {
      collection: "party", tags: ["party"], time: "15–40 min", players: "2+ squadre",
      icon: "🧠", title: "Trivial", badge: "🟣 Quiz · Modalità Kahoot", ...G("#a855f7"),
      desc: "Quasi 950 domande a 4 risposte in dieci categorie (Cultura generale, Geografia, Storia, Scienze, Cinema, Musica, Sport, Cibo, Animali e Italia) o tutte mischiate. Gioca col master oppure in modalità Kahoot: ogni squadra risponde dal proprio telefono.",
      link: "trivial.html",
      rules: ["Scegli le categorie (o Casuale) e quante domande fare.", "Classica: le squadre rispondono a voce, il master rivela e dà +1 a chi ha indovinato.", "Modalità Kahoot: sullo schermo appaiono codice e QR, ogni squadra entra dal telefono e tocca una delle 4 caselle. La risposta non si può cambiare.", "Kahoot: +1 a ogni squadra che indovina, +1 bonus alla più veloce (si può spegnere)."]
    },

    /* ===================== DRINKING GAMES ===================== */
    {
      collection: "drink", icon: "🍻", title: "Il Più Probabile", badge: "🟠 Most Likely To", ...G("#ff9f1c"),
      time: "libero", players: "3+ giocatori",
      desc: "Vota chi tra i tuoi amici è più propenso a… Chi prende più voti beve! 270 domande in quattro pacchetti: Classiche, Tra di noi, Spicy +18 ed Extra piccante.",
      link: "most-likely.html",
      rules: ["Si legge la domanda \"Chi è più propenso a…\".", "Al 3-2-1 tutti indicano contemporaneamente una persona.", "Chi riceve più voti beve un sorso per ogni voto."]
    },
    {
      collection: "drink", icon: "⚖️", title: "Dilemmi Morali", badge: "🔴 Dibattito & Etica", ...G("#ff2d55"),
      time: "libero", players: "2+ giocatori",
      desc: "Scelte impossibili: 135 dilemmi morali e per soldi più 50 \"Preferiresti…\" assurdi. Tocca A o B per contare i voti (variante da bere: chi resta in minoranza beve).",
      link: "dilemmi.html",
      rules: ["Si legge il dilemma con le due opzioni A e B.", "Ognuno vota e si contano i voti.", "Variante da bere: chi resta in minoranza beve un sorso."]
    },
    {
      collection: "drink", icon: "🙊", title: "Mai Dire Mai", badge: "🟣 Confessioni", ...G("#b06aff"),
      time: "libero", players: "3+ giocatori",
      desc: "\"Non ho mai…\": chi l'ha fatto beve! 170 frasi in tre pacchetti (Soft, Tra amici e Piccante +18) più il Mix e la regola del racconto: chi beve da solo deve spiegare.",
      link: "mai-dire-mai.html",
      rules: ["Si legge la frase \"Non ho mai…\".", "Chi invece l'ha fatto beve un sorso.", "Se beve una sola persona, deve raccontare com'è andata (o bere ancora)."]
    },
    {
      collection: "drink", icon: "🎭", title: "Obbligo o Verità", badge: "🔴 Classico Piccante", ...G("#ff4d8d"),
      time: "libero", players: "3+ giocatori",
      desc: "Il classico con i nomi dei presenti: il gioco sceglie a chi tocca, tu scegli Obbligo o Verità. Livelli Soft, Spicy e Bollente +18. Chi si rifiuta beve doppio!",
      link: "obbligo-verita.html",
      rules: ["Il gioco sceglie a caso il giocatore di turno.", "Il giocatore sceglie Obbligo o Verità e pesca una carta.", "Se si rifiuta beve 2 sorsi (o 1 shot, decidete voi)."]
    },
    {
      collection: "drink", icon: "🎡", title: "Ruota del Brindisi", badge: "🟡 Gira e Bevi", ...G("#ffc247"),
      time: "libero", players: "3+ giocatori",
      desc: "Gira la ruota: sorsi, shot, regole che durano un giro, sfide lampo, \"tutti bevono\" e caselle piccanti. Ogni giro una sorpresa diversa, con modalità Piccante +18.",
      link: "ruota-brindisi.html",
      rules: ["A turno ognuno gira la ruota.", "Si esegue quello che esce: sorsi, sfide, regole o domande.", "Le \"regole\" restano attive finché la ruota non ne estrae una nuova."]
    }
  ];

  window.PARTY_GAMES = window.ALL_GAMES.filter(g => g.collection === "party");
  window.DRINK_GAMES = window.ALL_GAMES.filter(g => g.collection === "drink");
})();
