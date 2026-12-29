# -*- coding: utf-8 -*-
"""Gera obrigado.html (página de obrigado após o formulário) a partir da index.html."""
import pathlib, re
RAIZ = pathlib.Path(__file__).resolve().parent.parent
BASE = (RAIZ / "index.html").read_text(encoding="utf-8")

def trecho(a, b):
    i = BASE.index(a); return BASE[i:BASE.index(b, i)]

CABECALHO = trecho('<header class="topo"', '</header>') + "</header>"
CABECALHO = CABECALHO.replace('href="#inicio" aria-label="FlareAds, voltar ao início"', 'href="/" aria-label="FlareAds, página inicial"')
CABECALHO = re.sub(r'<nav id="menu".*?</nav>', '<nav id="menu" aria-label="Seções do site"><a href="/#metodo">Método</a><a href="/#resultados">Resultados</a><a href="/#quem-somos">Quem somos</a></nav>', CABECALHO, flags=re.S)
CABECALHO = CABECALHO.replace('<a class="btn btn-lima" href="#diagnostico" data-cta="topo">Diagnóstico gratuito</a>', '<a class="btn btn-lima" href="#falar" data-cta="obrigado-topo">Falar com o especialista</a>')
CARDS = re.search(r'<div class="cases-video revela">.*?\n    </div>\n', BASE, re.S).group(0)
MODAL = trecho('<dialog class="modal" id="modal-video"', '<!-- INCLUSO -->')
RODAPE = trecho('<footer class="rodape">', '<div class="barra-cta"')

ZAP = '<svg width="26" height="26" viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.8-1.7l-.4-.3-3.8 1.2 1.2-3.7-.3-.4c-1.2-1.8-1.8-3.8-1.8-5.9C5.1 9.9 10 5.2 16 5.2s10.9 4.7 10.9 10.6S22 26.4 16 26.4zm6-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2.1-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.7 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.3.2-1.5-.1-.1-.3-.2-.7-.4z"/></svg>'

HTML = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Recebemos seus dados | FlareAds</title>
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="Recebemos seu pedido de diagnóstico gratuito. Fale agora com o especialista da FlareAds no WhatsApp.">
<meta name="theme-color" content="#03173D">
<link rel="icon" href="assets/favicon.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" href="fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/jakarta.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css">
<script>document.documentElement.classList.add("js")</script>
<script src="config.js"></script>
<script src="site.js" defer></script>
</head>
<body data-pagina="obrigado">

''' + CABECALHO + '''

<main id="inicio">

<section class="obg-hero">
  <div class="wrap obg-grade">
    <div class="obg-texto">
      <span class="obg-check" aria-hidden="true"><svg width="44" height="34" viewBox="0 0 12 10" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M1 5l3.5 3.5L11 1"/></svg></span>
      <p class="obg-etapa"><b>Etapa 1 de 2 concluída.</b> Falta só um passo.</p>
      <h1 id="obg-titulo">Recebemos seus dados!</h1>
      <p class="lead" id="obg-sub">Agora fale com o especialista da FlareAds no WhatsApp para agendar o seu diagnóstico gratuito. A conversa já abre com todas as suas informações, sem precisar repetir nada.</p>
      <div class="obg-acoes" id="falar">
        <a class="btn obg-zap" id="obg-zap" href="https://wa.me/5548996687436" target="_blank" rel="noopener" data-zap="obrigado">''' + ZAP + '''Falar com o especialista agora</a>
        <p class="obg-nota">Resposta rápida no horário comercial. A mensagem já vai pronta: é só tocar em enviar.</p>
      </div>
    </div>

    <aside class="obg-resumo" id="obg-resumo" aria-labelledby="obg-resumo-tit" hidden>
      <h2 id="obg-resumo-tit">Resumo do seu diagnóstico</h2>
      <p class="obg-resumo-sub">É isso que o especialista vai receber no WhatsApp.</p>
      <dl id="obg-dados"></dl>
      <p class="obg-corrigir">Algo errado? <a href="javascript:history.back()">Voltar e corrigir</a></p>
    </aside>
  </div>
</section>

<section class="secao secao-branca">
  <div class="wrap">
    <div class="cabeca">
      <h2>O que acontece agora.</h2>
      <p>Três passos simples, sem compromisso. Você só decide se quer seguir depois de ver o plano.</p>
    </div>
    <ol class="obg-passos">
      <li><span class="pino-p">1</span><h3>Fale com o especialista</h3><p>Toque no botão do WhatsApp. A gente confirma seus dados e marca o melhor horário para a reunião.</p></li>
      <li><span class="pino-p">2</span><h3>Reunião de diagnóstico</h3><p>Entendemos seu faturamento, o que mais vende, o ticket médio e seus canais de venda.</p></li>
      <li><span class="pino-p">3</span><h3>Plano para o seu negócio</h3><p>Na segunda reunião, apresentamos o plano com o Método Domínio Local™ e quanto custa.</p></li>
    </ol>
  </div>
</section>

<section class="secao secao-funda">
  <div class="wrap">
    <div class="cabeca">
      <h2>Enquanto isso, veja quem já cresce com a FlareAds.</h2>
      <p>Visitamos nossos clientes para entregar o resultado em mãos. Toque em um vídeo e ouça o que eles contam.</p>
    </div>
''' + CARDS + '''  </div>
</section>

''' + MODAL + '''<section class="final">
  <div class="wrap">
    <div>
      <h2>Seu diagnóstico está a um toque de distância.</h2>
      <p>Fale agora com o especialista e garanta o seu horário.</p>
    </div>
    <a class="btn btn-escuro" href="https://wa.me/5548996687436" target="_blank" rel="noopener" data-zap="obrigado-final" id="obg-zap-2">''' + ZAP + '''Falar no WhatsApp</a>
  </div>
</section>

</main>

''' + RODAPE + '''</body>
</html>
'''
(RAIZ / "obrigado.html").write_text(HTML, encoding="utf-8")
print("gerado: obrigado.html")
