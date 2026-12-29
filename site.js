/* FlareAds — interações do site, rastreamento e formulário.
   Sem dependências: carrega rápido, o que importa para tráfego pago. */
(function () {
  "use strict";

  var CFG = window.FLARE_CONFIG || {};
  var WHATS = CFG.whatsapp || "5548996687436";
  var temBanco = !!(CFG.supabaseUrl && CFG.supabaseKey);
  var calmo = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var ajustes = {};

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  function guarda(k, v) { try { sessionStorage.setItem(k, v); } catch (e) {} }
  function le(k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } }
  function aoVer(els, fn, opts) {
    if (!("IntersectionObserver" in window)) { els.forEach(fn); return; }
    var io = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (e) { if (e.isIntersecting) { fn(e.target); io.unobserve(e.target); } });
    }, opts || { threshold: 0.2 });
    els.forEach(function (el) { io.observe(el); });
  }

  var ano = $("#ano"); if (ano) ano.textContent = new Date().getFullYear();

  /* =========================================================
     1. Rastreamento: UTMs, pixels e eventos
     ========================================================= */
  var params = new URLSearchParams(location.search);
  ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term", "gclid", "fbclid"].forEach(function (k) {
    if (params.get(k)) guarda("flare_" + k, params.get(k));
  });
  if (!le("flare_landing")) guarda("flare_landing", location.href);
  if (!le("flare_referrer")) guarda("flare_referrer", document.referrer || "");

  /* API de Conversões (servidor): mesmo event_id do pixel, para a Meta contar uma vez só */
  function novoId() { return (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : Date.now() + "-" + Math.random().toString(36).slice(2); }
  function cookie(n) { var m = document.cookie.match("(?:^|; )" + n + "=([^;]*)"); return m ? decodeURIComponent(m[1]) : ""; }
  function capi(nome, id, extra) {
    if (!temBanco || !ajustes.meta_pixel_id) return;
    var fbc = cookie("_fbc");
    if (!fbc && le("flare_fbclid")) fbc = "fb.1." + Date.now() + "." + le("flare_fbclid");
    var corpo = Object.assign({ event_name: nome, event_id: id, url: location.href, fbp: cookie("_fbp"), fbc: fbc, external_id: visitanteId() }, extra || {});
    fetch(CFG.supabaseUrl + "/functions/v1/meta-capi", {
      method: "POST", keepalive: true,
      headers: { "Content-Type": "application/json", apikey: CFG.supabaseKey },
      body: JSON.stringify(corpo)
    }).catch(function () {});
  }

  function addScript(src) { var s = document.createElement("script"); s.async = true; s.src = src; document.head.appendChild(s); }
  function idValido(v, re) { v = (v || "").trim(); return re.test(v) ? v : ""; }

  function instalaTags(a) {
    var gtm = idValido(a.gtm_id, /^GTM-[A-Z0-9]+$/i);
    var ga4 = idValido(a.ga4_id, /^G-[A-Z0-9]+$/i);
    var ads = idValido(a.google_ads_id, /^AW-\d+$/i);
    var pixel = idValido(a.meta_pixel_id, /^\d{6,20}$/);
    window.dataLayer = window.dataLayer || [];
    if (gtm) {
      window.dataLayer.push({ "gtm.start": Date.now(), event: "gtm.js" });
      addScript("https://www.googletagmanager.com/gtm.js?id=" + encodeURIComponent(gtm));
    }
    if (ga4 || ads) {
      addScript("https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(ga4 || ads));
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag("js", new Date());
      if (ga4) window.gtag("config", ga4);
      if (ads) window.gtag("config", ads);
    }
    if (pixel) {
      /* Código base oficial do Meta Pixel */
      !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, document, "script", "https://connect.facebook.net/en_US/fbevents.js");
      window.fbq("init", pixel);
      var pvId = novoId();
      window.fbq("track", "PageView", {}, { eventID: pvId });
      capi("PageView", pvId);
    }
    if (a.head_code) {
      var tmp = document.createElement("div");
      tmp.innerHTML = a.head_code;
      Array.prototype.forEach.call(tmp.children, function (el) {
        if (el.tagName === "SCRIPT") {
          var s = document.createElement("script");
          Array.prototype.forEach.call(el.attributes, function (at) { s.setAttribute(at.name, at.value); });
          s.text = el.text;
          document.head.appendChild(s);
        } else {
          document.head.appendChild(el.cloneNode(true));
        }
      });
    }
  }

  /* Funções que esperam os pixels/tags carregarem (ex.: conversão na página de obrigado) */
  var prontos = [], configurado = false;
  function quandoPronto(fn) { configurado ? fn() : prontos.push(fn); }
  function marcaPronto() { configurado = true; prontos.splice(0).forEach(function (fn) { try { fn(); } catch (e) {} }); }

  if (!temBanco) marcaPronto();
  if (temBanco) {
    fetch(CFG.supabaseUrl + "/rest/v1/site_settings?id=eq.1&select=*", {
      headers: { apikey: CFG.supabaseKey }
    }).then(function (r) { return r.ok ? r.json() : []; })
      .then(function (rows) { ajustes = rows[0] || {}; instalaTags(ajustes); marcaPronto(); })
      .catch(function () { marcaPronto(); });
  }

  /* Registro de visita (alimenta o contador do painel) */
  function visitanteId() {
    var id = null;
    try { id = localStorage.getItem("flare_vid"); } catch (e) {}
    if (!id) {
      id = (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : String(Date.now()) + Math.random().toString(36).slice(2);
      try { localStorage.setItem("flare_vid", id); } catch (e) {}
    }
    return id;
  }
  function origemVisita() {
    if (le("flare_utm_source")) return le("flare_utm_source").slice(0, 120);
    if (le("flare_gclid")) return "Google Ads";
    if (le("flare_fbclid")) return "Meta Ads";
    var ref = le("flare_referrer");
    if (ref) { try { var h = new URL(ref).hostname.replace(/^www\./, ""); if (h !== location.hostname) return h.slice(0, 120); } catch (e) {} }
    return "";
  }
  if (temBanco && !/bot|crawl|spider|lighthouse/i.test(navigator.userAgent)) {
    var larg = window.innerWidth;
    fetch(CFG.supabaseUrl + "/rest/v1/page_views", {
      method: "POST", keepalive: true,
      headers: { apikey: CFG.supabaseKey, "Content-Type": "application/json", Prefer: "return=minimal" },
      body: JSON.stringify({
        visitante: visitanteId(),
        pagina: location.pathname.slice(0, 300),
        origem: origemVisita(),
        campanha: (le("flare_utm_campaign") || "").slice(0, 300) || null,
        dispositivo: larg < 768 ? "celular" : (larg < 1100 && "ontouchstart" in window ? "tablet" : "computador")
      })
    }).catch(function () {});
  }

  function evento(nome, dados) {
    dados = dados || {};
    window.dataLayer = window.dataLayer || [];
    var publico = Object.assign({ event: nome }, dados);
    delete publico.capi; // dados pessoais vão só para a API de Conversões, com hash
    window.dataLayer.push(publico);
    var mapa = { lead_enviado: "Lead", clique_whatsapp: "Contact", form_inicio: "InicioFormulario" };
    if (mapa[nome] && ajustes.meta_pixel_id) {
      var eid = novoId();
      if (window.fbq) {
        if (nome === "form_inicio") window.fbq("trackCustom", "InicioFormulario", {}, { eventID: eid });
        else window.fbq("track", mapa[nome], nome === "lead_enviado" ? { content_name: "Diagnóstico gratuito" } : {}, { eventID: eid });
      }
      capi(mapa[nome], eid, dados.capi);
    }
    if (window.gtag) {
      if (nome === "lead_enviado") {
        window.gtag("event", "generate_lead", { form_name: "diagnostico" });
        if (ajustes.google_ads_id && ajustes.google_ads_label) {
          window.gtag("event", "conversion", { send_to: ajustes.google_ads_id + "/" + ajustes.google_ads_label });
        }
      }
      if (nome === "clique_whatsapp") window.gtag("event", "contact", { method: "whatsapp", origem: dados.origem });
      if (nome === "form_inicio") window.gtag("event", "form_start", { form_name: "diagnostico" });
    }
  }

  $$("[data-zap]").forEach(function (a) {
    a.addEventListener("click", function () { evento("clique_whatsapp", { origem: a.getAttribute("data-zap") }); });
  });
  $$("[data-cta]").forEach(function (a) {
    a.addEventListener("click", function () { evento("clique_cta", { origem: a.getAttribute("data-cta") }); });
  });

  /* =========================================================
     2. Cabeçalho: fundo ao rolar, menu no celular, seção ativa
     ========================================================= */
  var topo = $("#topo");
  var barraCta = $("#barra-cta");
  var hero = $(".hero");
  var diag = $("#diagnostico");
  function aoRolar() {
    var y = window.scrollY;
    topo.classList.toggle("rolado", y > 20);
    if (barraCta && hero && diag) {
      var r = diag.getBoundingClientRect();
      var dentroForm = r.top < window.innerHeight && r.bottom > 0;
      barraCta.classList.toggle("mostra", y > hero.offsetHeight * 0.8 && !dentroForm);
    }
  }
  window.addEventListener("scroll", aoRolar, { passive: true });
  aoRolar();

  var menuBtn = $(".menu-btn");
  function fechaMenu() { document.body.classList.remove("menu-aberto"); topo.classList.remove("menu-ativo"); menuBtn.setAttribute("aria-expanded", "false"); }
  menuBtn.addEventListener("click", function () {
    var aberto = document.body.classList.toggle("menu-aberto");
    topo.classList.toggle("menu-ativo", aberto);
    menuBtn.setAttribute("aria-expanded", aberto ? "true" : "false");
  });
  $$("#menu a").forEach(function (a) { a.addEventListener("click", fechaMenu); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") fechaMenu(); });

  if ("IntersectionObserver" in window) {
    var links = {};
    $$("#menu a").forEach(function (a) { links[a.getAttribute("href").slice(1)] = a; });
    var ioSecao = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (e) {
        var l = links[e.target.id];
        if (l) l.classList.toggle("ativo", e.isIntersecting);
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    Object.keys(links).forEach(function (id) { var s = document.getElementById(id); if (s) ioSecao.observe(s); });
  }

  /* =========================================================
     3. Revelação dos blocos, contadores e foto com profundidade
     ========================================================= */
  aoVer($$(".revela"), function (el) { el.classList.add("visivel"); }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });

  function conta(el) {
    var alvo = parseFloat(el.getAttribute("data-conta"));
    var antes = el.getAttribute("data-antes") || "", depois = el.getAttribute("data-depois") || "";
    if (calmo) return;
    var ini = null, dur = 1600;
    function passo(t) {
      if (!ini) ini = t;
      var p = Math.min((t - ini) / dur, 1);
      var v = Math.round(alvo * (1 - Math.pow(1 - p, 3)));
      el.textContent = antes + v + depois;
      if (p < 1) requestAnimationFrame(passo);
    }
    el.textContent = antes + "0" + depois;
    requestAnimationFrame(passo);
  }
  aoVer($$("[data-conta]"), conta, { threshold: 0.6 });

  var tilt = $("[data-tilt]");
  if (tilt && !calmo && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    var area = tilt.parentElement;
    area.addEventListener("pointermove", function (e) {
      var r = area.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
      tilt.style.transform = "rotateY(" + (x * 7) + "deg) rotateX(" + (-y * 7) + "deg)";
    });
    area.addEventListener("pointerleave", function () { tilt.style.transform = ""; });
  }

  /* =========================================================
     4. Método Domínio Local: abas com avanço automático
     ========================================================= */
  var metodo = $("[data-metodo]");
  if (metodo) {
    var etapas = $$(".etapa", metodo);
    var barra = $(".progresso", metodo);
    var atual = 0, timer = null, usuarioMexeu = false;

    function mostraEtapa(i, foco) {
      atual = (i + etapas.length) % etapas.length;
      etapas.forEach(function (b, j) {
        var sel = j === atual;
        b.setAttribute("aria-selected", sel ? "true" : "false");
        b.tabIndex = sel ? 0 : -1;
        b.classList.toggle("feita", j < atual);
        document.getElementById(b.getAttribute("aria-controls")).hidden = !sel;
      });
      // A barra vai do centro do primeiro pino até o centro do pino ativo.
      var c0 = etapas[0].offsetLeft + etapas[0].offsetWidth / 2;
      var ca = etapas[atual].offsetLeft + etapas[atual].offsetWidth / 2;
      var p0 = etapas[0].querySelector(".pino");
      barra.style.left = (window.innerWidth <= 960 ? c0 : p0.offsetLeft + p0.offsetWidth / 2) + "px";
      barra.style.width = (window.innerWidth <= 960 ? ca - c0 : etapas[atual].offsetLeft - etapas[0].offsetLeft) + "px";
      if (foco) este.focus();
    }
    function para() { usuarioMexeu = true; clearInterval(timer); }
    etapas.forEach(function (b, i) {
      b.addEventListener("click", function () { para(); mostraEtapa(i); });
      b.addEventListener("keydown", function (e) {
        if (e.key === "ArrowRight") { para(); mostraEtapa(atual + 1, true); e.preventDefault(); }
        if (e.key === "ArrowLeft") { para(); mostraEtapa(atual - 1, true); e.preventDefault(); }
      });
    });
    window.addEventListener("resize", function () { mostraEtapa(atual); });
    mostraEtapa(0);

    if (!calmo && "IntersectionObserver" in window) {
      new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          clearInterval(timer);
          if (e.isIntersecting && !usuarioMexeu) timer = setInterval(function () { mostraEtapa(atual + 1); }, 4200);
        });
      }, { threshold: 0.5 }).observe(metodo);
    }
  }

  /* =========================================================
     5. Vídeos dos cases em janela
     ========================================================= */
  var modal = $("#modal-video");
  if (modal) {
    var player = $("video", modal);
    var legenda = $("[data-legenda]", modal);
    function fechaVideo() { player.pause(); if (modal.open) modal.close(); }
    $$("[data-video]").forEach(function (b) {
      b.addEventListener("click", function () {
        var capa = $("img", b);
        player.poster = capa ? capa.src : "";
        player.src = b.getAttribute("data-video");
        legenda.textContent = b.getAttribute("data-nome") || "";
        document.body.classList.add("travado");
        modal.setAttribute("aria-label", "Vídeo: " + (b.getAttribute("data-nome") || "depoimento"));
        if (typeof modal.showModal === "function") modal.showModal(); else modal.setAttribute("open", "");
        player.play().catch(function () {});
        evento("video_play", { video: b.getAttribute("data-nome") });
      });
    });
    $(".fechar", modal).addEventListener("click", fechaVideo);
    modal.addEventListener("click", function (e) { if (e.target === modal) fechaVideo(); });
    modal.addEventListener("close", function () {
      player.pause();
      player.removeAttribute("src"); player.load();
      document.body.classList.remove("travado");
    });
  }

  /* =========================================================
     6. Checklist "É para o seu negócio?"
     ========================================================= */
  var checks = $$("[data-checks] .check");
  var medidor = $("[data-medidor]");
  if (checks.length && medidor) {
    var tit = $("[data-medidor-titulo]", medidor), txt = $("[data-medidor-texto]", medidor), fill = $(".barra-m i", medidor);
    var msgs = [
      "Toque nos itens ao lado que combinam com o seu negócio.",
      "Um bom começo. Continue marcando o que faz sentido para você.",
      "Quase lá. Mais um item e o diagnóstico já vale a pena.",
      "Seu negócio tem o perfil que a FlareAds atende. Vale agendar o diagnóstico.",
      "Perfil muito alinhado. O diagnóstico vai mostrar onde estão suas oportunidades.",
      "Perfil ideal. Vamos conversar?"
    ];
    function atualiza() {
      var n = checks.filter(function (c) { return c.getAttribute("aria-pressed") === "true"; }).length;
      tit.textContent = n + " de " + checks.length + " marcados";
      txt.textContent = msgs[n];
      fill.style.width = (n / checks.length * 100) + "%";
      medidor.classList.toggle("ok", n >= 3);
    }
    checks.forEach(function (c) {
      c.addEventListener("click", function () {
        c.setAttribute("aria-pressed", c.getAttribute("aria-pressed") === "true" ? "false" : "true");
        atualiza();
      });
    });
  }

  /* =========================================================
     6b. Página de obrigado: resumo, WhatsApp com os dados e conversão
     ========================================================= */
  if (document.body.getAttribute("data-pagina") === "obrigado") {
    var lead = null;
    try { lead = JSON.parse(le("flare_lead") || "null"); } catch (e) { lead = null; }
    var zaps = [$("#obg-zap"), $("#obg-zap-2")];
    var linkZap = function (msg) { return "https://wa.me/" + WHATS + "?text=" + encodeURIComponent(msg); };

    if (lead && lead.nome) {
      var primeiro = String(lead.nome).trim().split(/\s+/)[0];
      $("#obg-titulo").textContent = "Recebemos seus dados, " + primeiro + "!";
      var linhas = [
        ["Nome", lead.nome], ["Empresa", lead.empresa], ["Segmento", lead.segmento],
        ["Faturamento mensal", lead.faturamento], ["Tráfego pago", lead.trafego],
        ["Como conheceu", lead.como_conheceu], ["Instagram", lead.instagram ? "@" + lead.instagram : ""],
        ["WhatsApp", lead.whatsapp], ["E-mail", lead.email]
      ].filter(function (p) { return p[1]; });
      var dl = $("#obg-dados");
      linhas.forEach(function (p) {
        var dt = document.createElement("dt"); dt.textContent = p[0];
        var dd = document.createElement("dd"); dd.textContent = p[1];
        dl.appendChild(dt); dl.appendChild(dd);
      });
      $("#obg-resumo").hidden = false;
      var voltar = $(".obg-corrigir a");
      if (voltar && lead.pagina) voltar.href = lead.pagina + "#diagnostico";

      var msg = (lead.nicho ? "Vim pela página de " + lead.nicho + " do site.\n" : "") +
        "Olá! Acabei de preencher o formulário de diagnóstico gratuito no site da FlareAds e quero falar com o especialista.\n\n" +
        "Nome: " + lead.nome + "\n" +
        "Empresa: " + lead.empresa + "\n" +
        "Segmento: " + lead.segmento + "\n" +
        "Faturamento mensal: " + lead.faturamento + "\n" +
        "Já investiu em tráfego pago: " + lead.trafego + "\n" +
        "Como conheceu a FlareAds: " + lead.como_conheceu + "\n" +
        (lead.instagram ? "Instagram: @" + lead.instagram + "\n" : "") +
        "WhatsApp: " + lead.whatsapp + "\n" +
        "E-mail: " + lead.email;
      zaps.forEach(function (z) { if (z) z.href = linkZap(msg); });

      // Conversão de lead: dispara uma única vez por envio, quando os pixels estiverem carregados
      var chave = "flare_conv_" + lead.id;
      if (!le(chave)) {
        guarda(chave, "1");
        quandoPronto(function () {
          evento("lead_enviado", { segmento: lead.segmento, faturamento: lead.faturamento, pagina_origem: lead.nicho || "principal",
            capi: { ph: lead.whatsapp, fn: lead.nome, em: lead.email, segmento: lead.segmento } });
        });
      }
    } else {
      // Acesso direto, sem formulário: mensagem genérica
      $("#obg-titulo").textContent = "Que bom ter você por aqui!";
      var etapa = $(".obg-etapa"); if (etapa) etapa.hidden = true;
      $("#obg-sub").textContent = "Fale com o especialista da FlareAds no WhatsApp para agendar o seu diagnóstico gratuito.";
      zaps.forEach(function (z) { if (z) z.href = linkZap("Olá! Vim pelo site da FlareAds e quero agendar meu diagnóstico gratuito."); });
    }
  }

  /* =========================================================
     7. Formulário de diagnóstico (tela única), que termina no WhatsApp
     ========================================================= */
  var form = $("#form-lead");
  if (!form) return;
  var whats = $("#f-whats");
  var insta = $("#f-insta");
  var iniciou = false;

  form.addEventListener("focusin", function () {
    if (!iniciou) { iniciou = true; evento("form_inicio"); }
  });

  whats.addEventListener("input", function () {
    var d = whats.value.replace(/\D/g, "");
    if (d.length > 11 && d.indexOf("55") === 0) d = d.slice(2);
    d = d.slice(0, 11);
    var f = d;
    if (d.length > 2) f = "(" + d.slice(0, 2) + ") " + d.slice(2);
    if (d.length > 6) f = "(" + d.slice(0, 2) + ") " + d.slice(2, d.length - 4) + "-" + d.slice(d.length - 4);
    whats.value = f;
  });
  if (insta) insta.addEventListener("blur", function () {
    insta.value = insta.value.trim().replace(/^https?:\/\/(www\.)?instagram\.com\//i, "").replace(/^@+/, "").replace(/[/?#].*$/, "");
  });

  var regras = {
    nome: function (v) { return v.trim().length >= 2; },
    email: function (v) { return /^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(v.trim()); },
    whatsapp: function (v) { return v.replace(/\D/g, "").length >= 10; },
    empresa: function (v) { return v.trim().length >= 2; }
  };
  function valida() {
    var primeiro = null;
    $$("[required]", form).forEach(function (el) {
      var v = el.value || "";
      var ok = regras[el.name] ? regras[el.name](v) : v.trim() !== "";
      var caixa = el.closest(".campo-p, .campo-s");
      if (caixa) caixa.classList.toggle("invalido", !ok);
      el.setAttribute("aria-invalid", ok ? "false" : "true");
      if (!ok && !primeiro) primeiro = el;
    });
    if (primeiro) primeiro.focus();
    return !primeiro;
  }
  $$("input, select", form).forEach(function (el) {
    el.addEventListener(el.tagName === "SELECT" ? "change" : "input", function () {
      var caixa = el.closest(".campo-p, .campo-s"); if (caixa) caixa.classList.remove("invalido");
    });
  });

  var enviando = false;
  // Se a pessoa voltar da página de obrigado, o botão volta ao normal
  window.addEventListener("pageshow", function () {
    enviando = false;
    var b = $("button[type=submit]", form);
    if (b && b.disabled) { b.disabled = false; b.innerHTML = b.getAttribute("data-texto") || b.innerHTML; }
  });
  var botaoEnviar = $("button[type=submit]", form);
  if (botaoEnviar) botaoEnviar.setAttribute("data-texto", botaoEnviar.innerHTML);
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (enviando || !valida()) return;
    enviando = true;

    var fd = new FormData(form);
    var val = function (k) { return String(fd.get(k) || "").trim(); };
    var d = {
      nome: val("nome"),
      email: val("email").toLowerCase(),
      whatsapp: val("whatsapp"),
      empresa: val("empresa"),
      instagram: val("instagram").replace(/^@+/, "") || null,
      segmento: val("segmento"),
      como_conheceu: val("como_conheceu"),
      faturamento: val("faturamento"),
      trafego: val("trafego")
    };
    var nicho = document.body.getAttribute("data-nicho");
    var slug = location.pathname.replace(/^\/|\.html$/g, "") || "inicio";
    var lead = Object.assign({ id: novoId(), nicho: nicho || "", pagina: location.origin + location.pathname, enviado_em: Date.now() }, d);
    guarda("flare_lead", JSON.stringify(lead));
    evento("form_enviado", { segmento: d.segmento, faturamento: d.faturamento, pagina: slug });

    var botao = $("button[type=submit]", form);
    botao.disabled = true;
    botao.textContent = "Enviando...";
    var destino = "/obrigado" + (slug !== "inicio" && slug !== "index" ? "?pagina=" + encodeURIComponent(slug) : "");
    var foi = false;
    var segue = function () { if (!foi) { foi = true; location.href = destino; } };

    if (temBanco) {
      fetch(CFG.supabaseUrl + "/rest/v1/leads", {
        method: "POST", keepalive: true,
        headers: { apikey: CFG.supabaseKey, "Content-Type": "application/json", Prefer: "return=minimal" },
        body: JSON.stringify(Object.assign({}, d, {
          utm_source: le("flare_utm_source"), utm_medium: le("flare_utm_medium"),
          utm_campaign: le("flare_utm_campaign"), utm_content: le("flare_utm_content"),
          utm_term: le("flare_utm_term"), gclid: le("flare_gclid"), fbclid: le("flare_fbclid"),
          pagina: lead.pagina, referrer: le("flare_referrer")
        }))
      }).then(segue, segue);
      setTimeout(segue, 3500); // se a rede demorar, segue mesmo assim (o envio continua em segundo plano)
    } else {
      segue();
    }
  });
})();
