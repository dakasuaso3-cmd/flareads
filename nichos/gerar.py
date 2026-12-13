# -*- coding: utf-8 -*-
"""
Gera as páginas de nicho da FlareAds (pizzaria.html, sushi.html, pilates.html)
a partir da página principal (index.html), reaproveitando cabeçalho, resultados,
formulário, "quem somos" e rodapé. Só muda o conteúdo de cada nicho.

Uso: python3 nichos/gerar.py   (rodar na raiz do site)
"""
import json, re, html as H, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
BASE = (RAIZ / "index.html").read_text(encoding="utf-8")
URL = "https://flareads.com.br"

OK = '<span class="marca-ok" aria-hidden="true"><svg width="12" height="10" viewBox="0 0 12 10" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M1 5l3.5 3.5L11 1"/></svg></span>'
CHECK = '<span class="caixa-c" aria-hidden="true"><svg width="14" height="11" viewBox="0 0 12 10" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M1 5l3.5 3.5L11 1"/></svg></span>'
SETA = '<svg width="18" height="14" viewBox="0 0 18 14" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M1 7h15M10 1l6 6-6 6"/></svg>'


def trecho(inicio, fim):
    a = BASE.index(inicio)
    b = BASE.index(fim, a)
    return BASE[a:b]


# ---------------------------------------------------------------------------
# Conteúdo de cada nicho
# ---------------------------------------------------------------------------
NICHOS = {
  "pizzaria": {
    "nome": "pizzaria",
    "segmento": "Pizzaria",
    "form": {'tag': 'Vamos encher sua pizzaria?', 'empresa': 'Nome da pizzaria', 'insta': 'Instagram da pizzaria', 'faturamento': 'Faturamento mensal da pizzaria', 'diag': 'Entendemos seu faturamento, as pizzas e combos que mais vendem, o ticket médio e quanto vem do delivery e dos aplicativos.'},
    "titulo_seo": "Tráfego Pago para Pizzarias em Criciúma/SC | FlareAds",
    "descricao": "Mais pedidos na sua pizzaria de segunda a domingo. Anúncios no Google e no Instagram para quem está com fome e perto de você. Diagnóstico gratuito.",
    "og_linhas": ["Tráfego pago para", "pizzarias em Criciúma"],
    "selo": "Tráfego pago para pizzarias em Criciúma/SC",
    "h1": "Mais pedidos na sua pizzaria, de segunda a domingo.",
    "lead": "Anúncios no Google e no Instagram para quem está com fome agora e mora perto de você. Os pedidos chegam no seu WhatsApp, e os números de cada campanha ficam abertos para você.",
    "prova": "<strong>+R$ 5 milhões</strong><br>gerados para uma churrascaria em Criciúma",
    "dores_titulo": "Se você tem pizzaria, provavelmente já passou por isso.",
    "dores_sub": "São os gargalos que mais aparecem quando a gente conversa com donos de pizzaria.",
    "dores": [
      ("Semana fraca", "Sexta e sábado lotam, mas de segunda a quarta o forno fica parado boa parte da noite."),
      ("Refém do aplicativo", "Boa parte dos pedidos vem pelo iFood, e a taxa come a margem de cada pizza."),
      ("Curtida não é pedido", "Você posta no Instagram, mas os pedidos não acompanham as curtidas."),
      ("Sem saber o retorno", "Já impulsionou post e não sabe dizer quantas pizzas aquilo vendeu."),
    ],
    "metodo_intro": "Veja como cada etapa do método funciona dentro de uma pizzaria. Clique nas etapas para ver o que fazemos em cada uma.",
    "metodo": [
      ("Aparecer", "Sua pizzaria aparece para quem pesquisa \"pizzaria perto de mim\" ou \"pizza delivery\" e para quem mora dentro do seu raio de entrega.",
       ["Google para quem pesquisa pizza na sua cidade, na hora do pedido.", "Instagram e Facebook só para quem está dentro do raio de entrega.", "Anúncios concentrados no fim de tarde e à noite, quando a decisão acontece."],
       "às 19h de uma terça, quem mora a poucos quilômetros e está pensando no jantar vê a sua pizza no Instagram."),
      ("Atrair", "Uma oferta que dá vontade de pedir agora, com a pizza como estrela do anúncio.",
       ["Orientação do que gravar: pizza saindo do forno, queijo puxando, borda recheada.", "Ofertas pensadas para os dias fracos, como combo de terça ou pizza família.", "Botão que leva direto ao seu WhatsApp ou ao seu cardápio."],
       "o anúncio de terça mostra o combo da noite, e quem clica já cai no WhatsApp com a mensagem pronta."),
      ("Converter", "O pedido precisa fechar rápido. Quanto menos etapas até a pizza ser pedida, mais vendas.",
       ["Caminho curto do anúncio até o pedido no WhatsApp.", "Ajuste de combos e cardápio para o que mais vende no anúncio.", "Acompanhamento de quantos contatos viraram pedido, e não só de cliques."],
       "a gente compara as campanhas pelo custo de cada pedido, não pelo número de curtidas."),
      ("Fidelizar", "Quem pediu uma vez precisa lembrar de você no próximo fim de semana.",
       ["Anúncios para quem já pediu, lembrando de você nos dias certos.", "Pedido direto no WhatsApp para depender menos dos aplicativos.", "Incentivo a avaliações no Google e indicação para amigos."],
       "o cliente que pediu no sábado vê sua oferta de novo na sexta seguinte."),
      ("Escalar", "Com os números na mão, dá para investir mais sabendo o que volta.",
       ["Mais verba nas campanhas que trazem pedido mais barato.", "Novos bairros e novos públicos testados com segurança.", "Previsibilidade para planejar massa, insumos e motoboys."],
       "quando a campanha de terça se paga, ela ganha mais verba e entra a de quarta."),
    ],
    "checks": [
      "Minha pizzaria fatura a partir de R$ 30 mil por mês.",
      "Os dias de semana são bem mais fracos que o fim de semana.",
      "Quero depender menos do iFood e vender mais pelo meu WhatsApp.",
      "Já impulsionei posts e não vi retorno claro em pedidos.",
      "Topo construir resultado no médio prazo, sem mágica de 30 dias.",
    ],
    "resultados_titulo": "Resultados reais em restaurantes da região.",
    "resultados_sub": "Pizzaria, churrascaria ou japonês: o método é o mesmo, e os números aparecem no caixa.",
    "ordem_videos": ["churrascaria", "japones", "farmacia"],
    "faq": [
      ("Tráfego pago funciona para pizzaria?", "Funciona muito bem, porque pizza é uma decisão rápida e local: a pessoa está com fome, perto de você e quer pedir agora. O anúncio certo, na hora certa, para quem está dentro do seu raio de entrega, vira pedido no mesmo dia."),
      ("Dá para anunciar só para o meu bairro ou raio de entrega?", "Sim. Tanto o Google quanto o Instagram e o Facebook permitem anunciar só para quem está em uma região definida. Assim você não paga por clique de quem não pode receber a sua pizza."),
      ("Preciso sair do iFood?", "Não. O objetivo é trazer mais pedidos pelo seu canal próprio, como o WhatsApp, para você depender menos das taxas dos aplicativos, sem abrir mão deles."),
      ("Quanto preciso investir em anúncios?", "Depende do tamanho da pizzaria, do raio de entrega e da sua meta. Na reunião de diagnóstico a gente entende seus números e indica um investimento inicial que faça sentido para o seu caixa."),
      ("Qual é o tempo mínimo de contrato?", "O contrato mínimo é de 6 meses. É o tempo para testar ofertas, públicos e horários e encontrar o que mais vende para a sua pizzaria, com previsibilidade."),
    ],
  },

  "sushi": {
    "nome": "restaurante japonês",
    "segmento": "Restaurante japonês",
    "form": {'tag': 'Vamos lotar seu restaurante?', 'empresa': 'Nome do restaurante', 'insta': 'Instagram do restaurante', 'faturamento': 'Faturamento mensal do restaurante', 'diag': 'Entendemos seu faturamento, o movimento do rodízio e do delivery, o ticket médio e os dias mais fracos da semana.'},
    "titulo_seo": "Tráfego Pago para Restaurante Japonês em Criciúma/SC | FlareAds",
    "descricao": "Mais mesas cheias e mais pedidos de sushi toda semana. Já geramos mais de R$ 1 milhão em vendas para um japonês em Criciúma. Diagnóstico gratuito.",
    "og_linhas": ["Tráfego pago para", "restaurante japonês"],
    "selo": "Tráfego pago para restaurantes japoneses em Criciúma/SC",
    "h1": "Mais mesas cheias e mais pedidos de sushi, toda semana.",
    "lead": "Anúncios no Google e no Instagram para quem está procurando comida japonesa na sua região, do rodízio ao delivery. Com os números de cada campanha abertos para você.",
    "prova": "<strong>+R$ 1 milhão em vendas</strong><br>para um restaurante japonês em Criciúma",
    "dores_titulo": "Se você tem restaurante japonês, conhece essa rotina.",
    "dores_sub": "São os gargalos que mais aparecem quando a gente conversa com donos de restaurante japonês.",
    "dores": [
      ("Salão vazio no meio da semana", "O rodízio lota no sábado, mas na terça e na quarta sobram mesas e peixe."),
      ("Muita concorrência", "Tem sushi em todo bairro, e o cliente escolhe quem aparece primeiro e passa mais confiança."),
      ("Delivery caro", "O delivery depende dos aplicativos, e a taxa pesa em cada combinado."),
      ("Foto bonita, pouca reserva", "As fotos dos pratos fazem sucesso no Instagram, mas não viram reserva nem pedido."),
    ],
    "metodo_intro": "Veja como cada etapa do método funciona dentro de um restaurante japonês. Clique nas etapas para ver o que fazemos em cada uma.",
    "metodo": [
      ("Aparecer", "Seu restaurante aparece para quem pesquisa \"sushi\", \"rodízio japonês\" ou \"comida japonesa\" na sua cidade.",
       ["Google para quem procura comida japonesa na região.", "Instagram e Facebook para quem mora ou trabalha perto do restaurante.", "Anúncios nos dias e horários em que a decisão acontece: almoço e noite."],
       "quem pesquisa \"rodízio de sushi em Criciúma\" encontra o seu restaurante antes dos concorrentes."),
      ("Atrair", "Comida japonesa vende pelos olhos. O anúncio precisa dar vontade de reservar.",
       ["Orientação do que gravar: o sushiman montando a barca, o rodízio chegando à mesa.", "Ofertas para os dias de menor movimento, como rodízio especial de terça.", "Botão direto para reserva ou pedido no WhatsApp."],
       "o vídeo da barca saindo da cozinha vira o anúncio de quinta, com reserva em um clique."),
      ("Converter", "Transformar o interesse em mesa reservada ou pedido fechado.",
       ["Reserva ou pedido no WhatsApp com a mensagem pronta.", "Datas especiais como gancho: aniversários, casais e grupos.", "Medição de quantos contatos viraram mesa ou pedido."],
       "a mensagem já chega com quantas pessoas e o dia da reserva, e a equipe só confirma."),
      ("Fidelizar", "Quem gostou do rodízio volta, e traz mais gente.",
       ["Anúncios para quem já veio, lembrando de você nos dias certos.", "Incentivo a avaliações no Google, que pesam muito na escolha de restaurante.", "Ações para aniversariantes do mês e grupos."],
       "o cliente que comemorou aniversário com você recebe a lembrança do rodízio no mês seguinte."),
      ("Escalar", "Com previsibilidade, dá para crescer sem perder o controle.",
       ["Mais verba no que lota o salão e vende no delivery.", "Novas cidades da região testadas com segurança.", "Previsibilidade para planejar equipe e compra de peixe."],
       "foi assim que um japonês em Urussanga passou de R$ 421 mil em vendas."),
    ],
    "checks": [
      "Meu restaurante fatura a partir de R$ 30 mil por mês.",
      "O movimento oscila muito entre a semana e o fim de semana.",
      "Quero mais reservas e pedidos pelo meu próprio WhatsApp.",
      "Já impulsionei posts e não vi retorno claro em mesas ou pedidos.",
      "Topo construir resultado no médio prazo, sem mágica de 30 dias.",
    ],
    "resultados_titulo": "Já fizemos isso por restaurantes japoneses da região.",
    "resultados_sub": "Os dois cases de japonês da FlareAds somam mais de R$ 1,4 milhão em vendas.",
    "ordem_videos": ["japones", "churrascaria", "farmacia"],
    "faq": [
      ("Vocês já atenderam restaurante japonês?", "Sim. Um restaurante japonês em Criciúma passou de R$ 1 milhão em vendas ao longo do projeto, e outro em Urussanga passou de R$ 421 mil, com recorde histórico de vendas."),
      ("Funciona para rodízio e para delivery?", "Funciona para os dois. As campanhas de rodízio focam em reservas e mesas cheias; as de delivery focam em pedidos no WhatsApp, para quem está dentro da área de entrega."),
      ("Dá para anunciar só para quem está perto do restaurante?", "Sim. Tanto o Google quanto o Instagram e o Facebook permitem anunciar só para quem está em uma região definida ao redor do restaurante."),
      ("Quanto preciso investir em anúncios?", "Depende do tamanho do restaurante, das cidades que você atende e da sua meta. Na reunião de diagnóstico a gente entende seus números e indica um investimento inicial que faça sentido."),
      ("Qual é o tempo mínimo de contrato?", "O contrato mínimo é de 6 meses. É o tempo para testar ofertas, públicos e horários e encontrar o que mais lota o seu salão, com previsibilidade."),
    ],
  },

  "pilates": {
    "nome": "clínica de fisioterapia e pilates",
    "segmento": "Fisioterapia ou pilates",
    "form": {'tag': 'Vamos encher sua agenda?', 'empresa': 'Nome da clínica ou estúdio', 'insta': 'Instagram da clínica ou estúdio', 'faturamento': 'Faturamento mensal da clínica', 'diag': 'Entendemos seu faturamento, quantos alunos e pacientes ativos você tem, os horários vagos e de onde vêm os novos alunos.'},
    "titulo_seo": "Tráfego Pago para Clínicas de Fisioterapia e Pilates em Criciúma/SC | FlareAds",
    "descricao": "Agenda cheia na sua clínica de fisioterapia ou estúdio de pilates. Anúncios no Google e no Instagram para quem procura perto de você. Diagnóstico gratuito.",
    "og_linhas": ["Tráfego pago para", "fisioterapia e pilates"],
    "selo": "Tráfego pago para fisioterapia e pilates em Criciúma/SC",
    "h1": "Agenda cheia na sua clínica de fisioterapia e pilates.",
    "lead": "Anúncios no Google e no Instagram para quem procura pilates ou fisioterapia perto de casa. Novos alunos e pacientes chegando pelo WhatsApp, com os números de cada campanha abertos para você.",
    "prova": "<strong>+70 empresas atendidas</strong><br>incluindo estúdios de pilates da região",
    "dores_titulo": "Se você tem clínica ou estúdio, conhece esses desafios.",
    "dores_sub": "São os gargalos que mais aparecem quando a gente conversa com donos de clínicas de fisioterapia e estúdios de pilates.",
    "dores": [
      ("Horários vagos", "A agenda lota de manhã cedo e no fim do dia, mas fica com buracos no meio da tarde."),
      ("Aluno que cancela", "Muitos alunos param depois de poucos meses, e é preciso repor a cada mês."),
      ("Depender só de indicação", "Tem mês bom e mês fraco, porque quase todo aluno novo vem por indicação."),
      ("Concorrência no bairro", "Abrem estúdios e academias novas por perto, e o aluno compara antes de escolher."),
    ],
    "metodo_intro": "Veja como cada etapa do método funciona dentro de uma clínica de fisioterapia ou estúdio de pilates. Clique nas etapas para ver o que fazemos em cada uma.",
    "metodo": [
      ("Aparecer", "Sua clínica aparece para quem pesquisa \"pilates perto de mim\", \"fisioterapia em Criciúma\" ou procura alívio para dores nas costas.",
       ["Google para quem procura pilates e fisioterapia na sua região.", "Instagram e Facebook para quem mora perto, pela faixa de idade e interesse.", "Presença no momento em que a pessoa decide cuidar da saúde."],
       "quem pesquisa \"pilates para dor nas costas\" perto da clínica encontra você primeiro."),
      ("Atrair", "Uma porta de entrada fácil para a pessoa conhecer a sua clínica.",
       ["Aula experimental ou avaliação como oferta de entrada.", "Orientação do que gravar: o espaço, os aparelhos e os profissionais.", "Mensagens para cada público: dor, postura, gestantes, terceira idade."],
       "o anúncio mostra o estúdio por dentro e oferece uma aula experimental com agendamento no WhatsApp."),
      ("Converter", "Transformar a aula experimental em matrícula ou plano de tratamento.",
       ["Agendamento direto no WhatsApp, com a mensagem pronta.", "Acompanhamento de quantas experimentais viram matrícula.", "Ajuste dos planos e da oferta para o que mais fecha."],
       "a gente mede quantas pessoas agendaram, quantas vieram e quantas se matricularam."),
      ("Fidelizar", "Aluno que fica mais tempo vale mais do que aluno novo.",
       ["Campanhas para ex-alunos voltarem.", "Incentivo a indicação de amigos e familiares.", "Avaliações no Google, que pesam na escolha de clínica."],
       "quem parou há três meses recebe um convite para voltar com uma condição especial."),
      ("Escalar", "Com a agenda previsível, dá para crescer com segurança.",
       ["Anúncios focados nos horários vagos da agenda.", "Novas modalidades e novos públicos testados com cuidado.", "Previsibilidade para contratar profissionais e abrir turmas."],
       "quando a tarde enche, a verba vai para a nova turma de pilates para gestantes."),
    ],
    "checks": [
      "Minha clínica ou estúdio fatura a partir de R$ 30 mil por mês.",
      "Tenho horários vagos na agenda que quero preencher.",
      "Quase todo aluno novo vem por indicação, e quero mais previsibilidade.",
      "Já impulsionei posts e não vi retorno claro em matrículas.",
      "Topo construir resultado no médio prazo, sem mágica de 30 dias.",
    ],
    "resultados_titulo": "Resultados reais de negócios locais da região.",
    "resultados_sub": "Clínica, farmácia ou restaurante: o método é o mesmo, e os números aparecem no caixa.",
    "ordem_videos": ["farmacia", "churrascaria", "japones"],
    "faq": [
      ("Tráfego pago funciona para clínica de fisioterapia e pilates?", "Funciona, porque a maioria das pessoas procura pilates e fisioterapia perto de casa ou do trabalho. Um anúncio bem direcionado, com uma porta de entrada fácil como a aula experimental, traz alunos e pacientes da sua região."),
      ("Anúncio na área da saúde tem regras?", "Tem. Os anúncios seguem as políticas da Meta e do Google para saúde e as regras éticas da fisioterapia: nada de promessa de cura nem de antes e depois. A gente comunica o cuidado, o espaço e os profissionais."),
      ("Vocês já atenderam estúdio de pilates?", "Sim, estúdios de pilates estão entre os negócios locais que a FlareAds atende, junto com restaurantes, farmácias, estética, e-commerce e indústria."),
      ("Quanto preciso investir em anúncios?", "Depende do tamanho da clínica, da quantidade de horários vagos e da sua meta. Na reunião de diagnóstico a gente entende seus números e indica um investimento inicial que faça sentido."),
      ("Qual é o tempo mínimo de contrato?", "O contrato mínimo é de 6 meses. É o tempo para testar ofertas e públicos e encontrar o que mais enche a sua agenda, com previsibilidade."),
    ],
  },
}


# ---------------------------------------------------------------------------
# Peças reaproveitadas da página principal
# ---------------------------------------------------------------------------
CABECALHO = trecho('<header class="topo"', '</header>') + "</header>"
CABECALHO = CABECALHO.replace('href="#inicio" aria-label="FlareAds, voltar ao início"', 'href="/" aria-label="FlareAds, página inicial"')
NUMEROS = trecho("<!-- NÚMEROS -->", "<!-- SEM PROMESSA MILAGROSA -->")
RESULTADOS = trecho("<!-- RESULTADOS -->", "<!-- INCLUSO -->")
INCLUSO = trecho("<!-- INCLUSO -->", "<!-- PARA QUEM É -->")
DIAGNOSTICO = trecho("<!-- DIAGNÓSTICO -->", "<!-- QUEM SOMOS -->")
QUEM = trecho("<!-- QUEM SOMOS -->", "<!-- TRÁFEGO PAGO EM CRICIÚMA -->")
FINAL = trecho("<!-- CHAMADA FINAL -->", "</main>")
RODAPE = trecho('<footer class="rodape">', "</body>")
HERO = trecho("<!-- HERO -->", "<!-- NÚMEROS -->")


def video_cards(ordem):
    bloco = re.search(r'(<div class="cases-video revela">)(.*?)(\n    </div>\n\n    <h3 class="outros-tit)', RESULTADOS, re.S)
    cards = [c + '\n' for c in re.findall(r'      <button class="cv".*?</button>', bloco.group(2), re.S)]
    por_nome = {}
    for c in cards:
        chave = re.search(r'depoimento-([a-z]+)\.mp4', c).group(1)
        por_nome[chave] = c
    return bloco.group(1) + "\n" + "".join(por_nome[k] for k in ordem)


def resultados(n):
    r = RESULTADOS
    r = re.sub(r'<h2>Nossos clientes falam por nós\.</h2>', "<h2>" + H.escape(n["resultados_titulo"]) + "</h2>", r)
    r = r.replace("<p>Quando o cliente bate a meta, a gente vai até lá entregar o resultado em mãos. Toque em um vídeo e ouça o que eles contam.</p>",
                  "<p>" + H.escape(n["resultados_sub"]) + " Toque em um vídeo e ouça o que os donos contam.</p>")
    inicio = r.index('<div class="cases-video revela">')
    fim = r.index("    </div>\n\n    <h3 class=\"outros-tit")
    r = r[:inicio] + video_cards(n["ordem_videos"]) + r[fim:]
    return r


def formulario(n):
    d = DIAGNOSTICO
    a = d.index("<!--segmento-->")
    b = d.index("<!--/segmento-->") + len("<!--/segmento-->")
    d = d[:a] + '<input type="hidden" name="segmento" value="' + H.escape(n["segmento"]) + '">' + d[b:]
    f = n["form"]
    d = d.replace('<p class="tag-diag">Vamos acelerar?</p>', '<p class="tag-diag">' + H.escape(f["tag"]) + '</p>')
    d = d.replace('data-rotulo-empresa>Nome da empresa</label>', 'data-rotulo-empresa>' + H.escape(f["empresa"]) + '</label>')
    d = d.replace('placeholder="Nome da empresa" required><span class="erro">Digite o nome da empresa.</span>',
                  'placeholder="' + H.escape(f["empresa"]) + '" required><span class="erro">Digite o ' + H.escape(f["empresa"].lower()) + '.</span>')
    d = d.replace('data-rotulo-insta>Instagram da empresa</label>', 'data-rotulo-insta>' + H.escape(f["insta"]) + '</label>')
    d = d.replace('placeholder="Instagram da empresa"', 'placeholder="' + H.escape(f["insta"]) + '"')
    d = d.replace("<label for=\"f-fat\">Faturamento mensal da empresa <i>*</i></label>", "<label for=\"f-fat\">" + H.escape(f["faturamento"]) + " <i>*</i></label>")
    d = d.replace("Entendemos seu faturamento, o que mais vende e seus canais de venda.", H.escape(f["diag"]))
    return d


def hero(n):
    h = HERO
    h = re.sub(r'</svg></i>Gestão de tráfego pago em Criciúma/SC</span>', '</svg></i>' + H.escape(n["selo"]) + '</span>', h)
    h = h.replace('<span class="h1-txt">Mais clientes no seu negócio, com números que você enxerga.</span>', '<span class="h1-txt">' + H.escape(n["h1"]) + '</span>')
    h = re.sub(r'<p class="lead">.*?</p>', '<p class="lead">' + H.escape(n["lead"]) + '</p>', h, count=1, flags=re.S)
    h = h.replace('href="#resultados">Ver resultados</a>', 'href="#metodo">Ver como funciona</a>')
    h = re.sub(r'<p><strong>\+70 empresas atendidas</strong><br>Para negócios que faturam a partir de R\$ 30 mil por mês\.</p>', '<p>' + n["prova"] + '</p>', h)
    return h


def dores(n):
    itens = "".join('<li><span class="dor-num" aria-hidden="true">!</span><div><h3>' + H.escape(t) + '</h3><p>' + H.escape(d) + '</p></div></li>' for t, d in n["dores"])
    return ('<!-- DORES -->\n<section class="secao">\n  <div class="wrap">\n    <div class="cabeca revela">\n      <h2>' + H.escape(n["dores_titulo"]) + '</h2>\n      <p>' + H.escape(n["dores_sub"]) + ' É exatamente isso que o método resolve.</p>\n    </div>\n'
            '    <ul class="dores revela">' + itens + '</ul>\n  </div>\n</section>\n\n')


def metodo(n):
    abas = ""
    paineis = ""
    for i, (nome, desc, itens, pratica) in enumerate(n["metodo"], 1):
        sel = "true" if i == 1 else "false"
        tab = "" if i == 1 else ' tabindex="-1"'
        abas += '        <button class="etapa" role="tab" id="et-%d" aria-controls="pn-%d" aria-selected="%s"%s><span class="pino">%d</span><span class="nome">%s</span></button>\n' % (i, i, sel, tab, i, nome)
        lis = "".join("<li>" + OK + H.escape(x) + "</li>" for x in itens)
        paineis += ('      <div class="painel-etapa" role="tabpanel" id="pn-%d" aria-labelledby="et-%d"%s>\n'
                    '        <div><span class="num">Etapa %d de 5</span><h3>%s</h3><p>%s</p><p class="na-pratica"><b>Na prática:</b> %s</p></div>\n'
                    '        <ul>%s</ul>\n      </div>\n') % (i, i, "" if i == 1 else " hidden", i, nome, H.escape(desc), H.escape(pratica), lis)
    return ('<!-- MÉTODO -->\n<section class="secao secao-azul" id="metodo">\n  <div class="wrap">\n    <div class="cabeca revela">\n      <div>\n'
            '        <p class="rotulo"><svg width="16" height="16" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><circle cx="7.5" cy="7.5" r="5.5"/><path d="M12 12l4.5 4.5"/></svg>Método Domínio Local™</p>\n'
            '        <h2>O Método Domínio Local™ aplicado à sua ' + (H.escape(n["nome"]) if n["nome"] != "restaurante japonês" else "cozinha japonesa") + '.</h2>\n      </div>\n'
            '      <p>' + H.escape(n["metodo_intro"]) + '</p>\n    </div>\n\n    <div class="metodo revela" data-metodo>\n'
            '      <div class="etapas" role="tablist" aria-label="Etapas do método">\n        <span class="progresso" aria-hidden="true"></span>\n' + abas + '      </div>\n\n' + paineis +
            '    </div>\n  </div>\n</section>\n\n')


def para_quem(n):
    botoes = "".join('      <button class="check" type="button" aria-pressed="false">' + CHECK + H.escape(c) + '</button>\n' for c in n["checks"])
    return ('<!-- PARA QUEM É -->\n<section class="secao">\n  <div class="wrap para-quem">\n    <div class="revela">\n'
            '      <h2>A FlareAds é para o seu negócio?</h2>\n'
            '      <p class="lead" style="margin-top:18px;color:var(--cinza)">Marque o que descreve o seu negócio hoje. Em poucos segundos você descobre se o diagnóstico vale a pena.</p>\n'
            '      <div class="medidor" data-medidor aria-live="polite">\n        <strong data-medidor-titulo>0 de 5 marcados</strong>\n        <div class="barra-m"><i></i></div>\n'
            '        <p data-medidor-texto>Toque nos itens ao lado que combinam com o seu negócio.</p>\n'
            '        <a class="btn btn-escuro" href="#diagnostico" data-cta="checklist">Quero meu diagnóstico gratuito</a>\n      </div>\n    </div>\n'
            '    <div class="checks revela" data-checks>\n' + botoes + '    </div>\n  </div>\n</section>\n\n')


def faq(n):
    itens = "".join('      <details><summary>' + H.escape(q) + '</summary><div class="resp"><p>' + H.escape(a) + '</p></div></details>\n' for q, a in n["faq"])
    return ('<!-- FAQ -->\n<section class="secao" id="duvidas">\n  <div class="wrap faq-layout">\n    <div class="revela"><p class="rotulo">Dúvidas</p><h2>Perguntas frequentes.</h2></div>\n'
            '    <div class="faq revela">\n' + itens + '    </div>\n  </div>\n</section>\n\n')


def cabeca_html(slug, n):
    url = URL + "/" + slug
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#servico", "name": n["titulo_seo"].split(" | ")[0], "serviceType": "Gestão de tráfego pago",
         "description": n["descricao"], "url": url, "areaServed": [{"@type": "City", "name": "Criciúma"}, {"@type": "State", "name": "Santa Catarina"}],
         "audience": {"@type": "BusinessAudience", "name": "Donos de " + n["nome"]},
         "provider": {"@type": "ProfessionalService", "@id": URL + "/#empresa", "name": "FlareAds", "url": URL + "/",
                      "telephone": "+55-48-99668-7436", "address": {"@type": "PostalAddress", "addressLocality": "Criciúma", "addressRegion": "SC", "addressCountry": "BR"}}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "FlareAds", "item": URL + "/"},
            {"@type": "ListItem", "position": 2, "name": n["titulo_seo"].split(" | ")[0], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in n["faq"]]}]}
    t = H.escape(n["titulo_seo"])
    d = H.escape(n["descricao"])
    img = URL + "/assets/og-" + slug + ".jpg"
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="geo.region" content="BR-SC">
<meta name="geo.placename" content="Criciúma">
<meta property="og:type" content="website">
<meta property="og:site_name" content="FlareAds">
<meta property="og:locale" content="pt_BR">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{img}">
<meta name="theme-color" content="#03173D">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False, separators=(",", ":"))}</script>
<link rel="icon" href="assets/favicon.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" href="assets/davi-silva.webp" as="image" type="image/webp" fetchpriority="high">
<link rel="preload" href="fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/jakarta.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css">
<script>document.documentElement.classList.add("js")</script>
<script src="config.js"></script>
<script src="site.js" defer></script>
</head>
'''


def pagina(slug, n):
    partes = [
        cabeca_html(slug, n),
        '<body data-nicho="' + H.escape(n["nome"]) + '">\n\n',
        CABECALHO, "\n\n<main id=\"inicio\">\n\n",
        hero(n), NUMEROS, dores(n), metodo(n), resultados(n), INCLUSO, para_quem(n), formulario(n), QUEM, faq(n), FINAL,
        "</main>\n\n", RODAPE, "</body>\n</html>\n",
    ]
    return "".join(partes)


if __name__ == "__main__":
    for slug, n in NICHOS.items():
        (RAIZ / (slug + ".html")).write_text(pagina(slug, n), encoding="utf-8")
        print("gerado:", slug + ".html")
