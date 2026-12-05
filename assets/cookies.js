/* COOKIE ME : données des 10 recettes, boîte partagée, en-tête et pied de page communs.
   Textes et accords des dix recettes. */
window.CM = (() => {
  const COOKIES = [
    {n:"01", slug:"dark-choco", nom:"Dark Choco", court:"Dark", ton:"Chocolat noir, cœur fondant", encre:"#3B1E12",
     desc:"Chocolat noir intense, grosses pépites et pâte généreuse",
     long:"Une pâte épaisse, dorée sur les bords, et de gros morceaux de chocolat noir qui fondent au centre. Quelques cristaux de fleur de sel sur le dessus.",
     ingr:["Chocolat noir en morceaux","Beurre","Cassonade","Fleur de sel"], envie:"chocolat", force:"intense", coeur:true,
     accords:["Un espresso","Un verre de lait froid"]},
    {n:"02", slug:"salted-caramel", nom:"Salted Caramel", court:"Caramel", ton:"Caramel au beurre salé", encre:"#8F4A1A",
     desc:"Caramel beurre salé et cœur coulant",
     long:"Une pâte blonde avec un cœur de caramel au beurre salé, qui coule quand on casse le cookie. Fleur de sel sur le dessus.",
     ingr:["Caramel au beurre salé","Beurre demi-sel","Sucre roux","Fleur de sel"], envie:"gourmand", force:"doux", coeur:true,
     accords:["Un café crème","Un thé noir"]},
    {n:"03", slug:"raspberry-fleur-de-sel", nom:"Raspberry Fleur de Sel", court:"Framboise", ton:"Framboise et chocolat blanc", encre:"#9A2742",
     desc:"Framboise, chocolat blanc et pointe de fleur de sel",
     long:"Des framboises qui éclatent à la cuisson, des morceaux de chocolat blanc et une pointe de fleur de sel. Acidulé et sucré à la fois.",
     ingr:["Framboises","Chocolat blanc","Fleur de sel","Beurre"], envie:"fruit", force:"intense", coeur:false,
     accords:["Un thé glacé","Une limonade"]},
    {n:"04", slug:"pistachio-dream", nom:"Pistachio Dream", court:"Pistache", ton:"Pistache et chocolat blanc", encre:"#56663A",
     desc:"Crème de pistache et éclats de pistaches torréfiées",
     long:"Une pâte dorée avec des pistaches torréfiées et du chocolat blanc, et un cœur de crème de pistache.",
     ingr:["Crème de pistache","Pistaches torréfiées","Chocolat blanc","Beurre"], envie:"gourmand", force:"doux", coeur:true,
     accords:["Un latte","Un thé vert"]},
    {n:"05", slug:"lemon-cloud", nom:"Lemon Cloud", court:"Citron", ton:"Citron et chocolat blanc", encre:"#735A12",
     desc:"Citron, chocolat blanc et zestes",
     long:"Le plus léger des dix : une pâte claire aux zestes de citron, avec des pépites de chocolat blanc.",
     ingr:["Zestes de citron","Chocolat blanc","Beurre","Sucre"], envie:"fruit", force:"doux", coeur:false,
     accords:["Une citronnade","Un thé blanc"]},
    {n:"06", slug:"peanut-butter", nom:"Peanut Butter", court:"Cacahuète", ton:"Cacahuète et chocolat au lait", encre:"#7E5218",
     desc:"Beurre de cacahuète, chocolat au lait et cacahuètes grillées",
     long:"Un cookie épais au beurre de cacahuète, avec du chocolat au lait et des cacahuètes grillées. Le centre reste tendre.",
     ingr:["Beurre de cacahuète","Chocolat au lait","Cacahuètes grillées","Cassonade"], envie:"gourmand", force:"intense", coeur:true,
     accords:["Un verre de lait","Un chocolat chaud"]},
    {n:"07", slug:"triple-choco", nom:"Triple Choco", court:"Triple", ton:"Noir, lait et blanc", encre:"#522A2A",
     desc:"Chocolat noir, chocolat au lait et chocolat blanc",
     long:"Une pâte au cacao, proche d'un brownie, avec trois chocolats en morceaux : noir, lait et blanc.",
     ingr:["Cacao","Chocolat noir","Chocolat au lait","Chocolat blanc"], envie:"chocolat", force:"intense", coeur:false,
     accords:["Un chocolat chaud","Un espresso"]},
    {n:"08", slug:"speculoos-crunch", nom:"Speculoos Crunch", court:"Spéculoos", ton:"Spéculoos et cannelle", encre:"#874320",
     desc:"Pâte de spéculoos, éclats de biscuits et cannelle",
     long:"Une pâte à la cannelle, des éclats de biscuit spéculoos pour le croquant et un cœur de pâte de spéculoos.",
     ingr:["Pâte de spéculoos","Biscuits spéculoos","Cannelle","Cassonade"], envie:"gourmand", force:"doux", coeur:true,
     accords:["Un café","Un chaï latte"]},
    {n:"09", slug:"blueberry-white", nom:"Blueberry White", court:"Myrtille", ton:"Myrtille et chocolat blanc", encre:"#3F3E73",
     desc:"Myrtilles et chocolat blanc",
     long:"Une pâte dorée avec un cœur de myrtilles et de chocolat blanc fondu.",
     ingr:["Myrtilles","Chocolat blanc","Beurre","Sucre roux"], envie:"fruit", force:"doux", coeur:true,
     accords:["Un smoothie","Un thé aux fruits rouges"]},
    {n:"10", slug:"noisette-praline", nom:"Noisette Praliné", court:"Praliné", ton:"Praliné et noisettes", encre:"#6B4A2B",
     desc:"Praliné noisette, noisettes torréfiées et chocolat",
     long:"Une pâte au cacao, des noisettes torréfiées concassées et une noisette entière enrobée de praliné au centre.",
     ingr:["Praliné noisette","Noisettes torréfiées","Cacao","Chocolat au lait"], envie:"chocolat", force:"intense", coeur:true,
     accords:["Un café noisette","Un chocolat chaud"]}
  ];
  COOKIES.forEach(c => c.photo = `assets/photos/${c.n}-${c.slug}.webp`);
  const trouver = n => COOKIES.find(c => c.n === n);

  const store = {
    get(k, d){ try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch { return d; } },
    set(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch {} }
  };
  /* La boîte : une liste de numéros, le même cookie peut y être plusieurs fois */
  const boite = {
    taille(){ return store.get("cm-taille", 6); },
    setTaille(t){ store.set("cm-taille", t); store.set("cm-boite", this.liste().slice(0, t)); majCompteur(); },
    liste(){ return (store.get("cm-boite", []) || []).filter(trouver); },
    combien(n){ return this.liste().filter(x => x === n).length; },
    pleine(){ return this.liste().length >= this.taille(); },
    ajouter(n){ const l = this.liste(); if (l.length >= this.taille()) return false; l.push(n); store.set("cm-boite", l); majCompteur(); return true; },
    retirerUn(n){ const l = this.liste(), i = l.lastIndexOf(n); if (i < 0) return; l.splice(i, 1); store.set("cm-boite", l); majCompteur(); },
    retirerCase(i){ const l = this.liste(); l.splice(i, 1); store.set("cm-boite", l); majCompteur(); },
    vider(){ store.set("cm-boite", []); majCompteur(); }
  };
  function majCompteur(){ const b = document.getElementById("compteur"); if (b) b.textContent = boite.liste().length; }
  const annonce = t => { const a = document.getElementById("annonce"); if (a) a.textContent = t; };

  const ICONES = `<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-boite" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8l9-4 9 4v9l-9 4-9-4z"/><path d="M3 8l9 4 9-4M12 12v9"/></symbol>
  <symbol id="i-plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></symbol>
  <symbol id="i-moins" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M5 12h14"/></symbol>
  <symbol id="i-ok" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></symbol>
  <symbol id="i-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></symbol>
  <symbol id="i-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
  <symbol id="i-fleche" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
  <symbol id="i-retour" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M11 6l-6 6 6 6"/></symbol>
  <symbol id="i-photo" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="6" width="18" height="14" rx="3"/><circle cx="12" cy="13" r="3.5"/><path d="M8 6l1.5-2h5L16 6"/></symbol>
  <symbol id="logo-rond" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#60351F"/><circle cx="50" cy="50" r="41" fill="none" stroke="#F7EEE4" stroke-width="1.6" stroke-dasharray="3 3"/><circle cx="50" cy="46" r="20" fill="#A66B42"/><circle cx="43" cy="40" r="3.4" fill="#60351F"/><circle cx="56" cy="44" r="2.8" fill="#60351F"/><circle cx="47" cy="53" r="3" fill="#60351F"/><circle cx="58" cy="54" r="2.2" fill="#60351F"/><path d="M50 76c-5-3.6-8-6.4-8-9.4a4 4 0 0 1 8-1.2 4 4 0 0 1 8 1.2c0 3-3 5.8-8 9.4z" fill="#F7EEE4"/></symbol>
</svg>`;
  const INSTA = "https://www.instagram.com/accounts/emailsignup/", TIKTOK = "https://www.tiktok.com/";
  const PAGES = [["index.html","Accueil"],["cookies.html","Nos cookies"],["histoire.html","Notre histoire"],["savoir-faire.html","Fabrication"],["journal.html","Le blog"],["contact.html","Contact"]];

  function cadre(courante){
    document.body.insertAdjacentHTML("afterbegin", ICONES);
    const h = document.querySelector("header.entete");
    if (h) h.innerHTML = `<div class="wrap">
      <a class="logo" href="index.html" aria-label="COOKIE ME, accueil"><svg aria-hidden="true"><use href="#logo-rond"/></svg><span>COOKIE ME</span></a>
      <nav class="nav" aria-label="Navigation principale">
        <ul id="menu">${PAGES.map(([u,t]) => `<li><a href="${u}"${u === courante ? ' aria-current="page"' : ""}>${t}</a></li>`).join("")}</ul>
        <a class="boite-lien" href="index.html#boite"><svg aria-hidden="true"><use href="#i-boite"/></svg><span>Ma boîte</span><b id="compteur" aria-label="cookies dans ma boîte">0</b></a>
        <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="Ouvrir le menu"><svg aria-hidden="true"><use href="#i-menu"/></svg></button>
      </nav></div>`;
    const f = document.querySelector("footer.pied");
    if (f) f.innerHTML = `<div class="wrap">
      <div><p class="signature">Une bouchée de bonheur</p><p style="margin-top:8px;color:var(--texte-2)">Une question ou un coffret à offrir : <a class="lien" href="contact.html">écrivez-nous</a></p></div>
      <div><h2>Nous trouver</h2><ul><li>Champigny-sur-Marne (Val-de-Marne)</li><li>7 jours sur 7, de 10 h à 19 h</li><li><a href="mailto:jason.seban.pati@hotmail.fr">jason.seban.pati@hotmail.fr</a></li></ul></div>
      <div><h2>Nous suivre</h2><ul><li><a href="${INSTA}" target="_blank" rel="noopener">Instagram</a></li><li><a href="${TIKTOK}" target="_blank" rel="noopener">TikTok</a></li><li><a href="journal.html">Le blog</a></li></ul></div></div>`;
    if (!document.getElementById("annonce")) document.body.insertAdjacentHTML("beforeend", '<p id="annonce" aria-live="polite"></p>');
    const mb = document.querySelector(".menu-btn"), nav = document.querySelector(".nav");
    if (mb) {
      mb.addEventListener("click", () => { const o = mb.getAttribute("aria-expanded") !== "true"; mb.setAttribute("aria-expanded", o); nav.classList.toggle("ouvert", o); });
      document.getElementById("menu").addEventListener("click", e => { if (e.target.closest("a")) { mb.setAttribute("aria-expanded", false); nav.classList.remove("ouvert"); } });
    }
    majCompteur();
  }

  /* Bouton « Ajouter à ma boîte » : chaque clic ajoute un cookie de plus.
     En dessous, une ligne dit combien il y en a déjà et mène à la boîte. */
  function brancherAjout(btn, getN, court){
    let info = btn.parentElement.querySelector(".dans-boite");
    if (!info) { info = document.createElement("p"); info.className = "dans-boite"; btn.insertAdjacentElement("afterend", info); }
    const maj = () => {
      const n = getN(), c = trouver(n), k = boite.combien(n), total = boite.liste().length, t = boite.taille(), pleine = boite.pleine();
      btn.querySelector("span").textContent = pleine ? "Boîte pleine" : k ? (court ? "Encore un" : "En ajouter un autre") : (court ? "Ajouter" : "Ajouter à ma boîte");
      btn.disabled = pleine;
      btn.setAttribute("aria-label", pleine ? "Boîte pleine" : `Ajouter un ${c.nom} à ma boîte`);
      info.innerHTML = total ? `${k ? `${k} ${c.court} · ` : ""}${total} sur ${t} dans votre boîte · <a href="index.html#boite">Voir ma boîte</a>` : `Boîte de ${t} cookies à composer`;
    };
    btn.addEventListener("click", () => {
      const c = trouver(getN());
      annonce(boite.ajouter(c.n) ? `${c.nom} ajouté. ${boite.combien(c.n)} dans votre boîte` : "Votre boîte est pleine");
      document.dispatchEvent(new CustomEvent("cm:boite"));
    });
    document.addEventListener("cm:boite", maj);
    return maj;
  }

  return {COOKIES, trouver, boite, cadre, annonce, brancherAjout};
})();
