"""Semana 9 (17/12 a 23/12/2026) — grade de séries (modelos A–H).
Gera os JSON em specs/. Carrosséis: python3 render.py specs/<id>.json <saida> · Reels: python3 reel.py specs/<id>.json <saida>"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from modelos import *  # noqa

D = pathlib.Path(__file__).parent


def status_campanha(status, motivo):
    """Ilustração genérica de status de campanha."""
    return ("<div class='card' style='padding:34px 36px'>"
            "<div style='font-size:24px;color:#5f6368'>Status · ilustração</div>"
            f"<div style='font-size:40px;font-weight:600;margin:14px 0 10px;color:#202124'>{status}</div>"
            f"<div style='font-size:26px;color:#3c4043;line-height:1.45'>{motivo}</div></div>")


def url_box(url, nota):
    """Ilustração genérica de URL com parâmetro."""
    return ("<div class='card' style='padding:34px 36px'>"
            "<div style='font-size:24px;color:#5f6368'>URL · ilustração</div>"
            f"<div style='font-size:30px;font-weight:600;margin:14px 0 10px;color:#202124;word-break:break-all'>{url}</div>"
            f"<div style='font-size:26px;color:#3c4043;line-height:1.45'>{nota}</div></div>")


CARROSSEIS = {
 # Qui 17/12 · A · Tutorial — públicos em modo Observação
 "2026-12-17_carrossel": [
  a_capa("Adicione <span class='o'>públicos</span> em modo Observação", "Passo a passo para entender quem clica sem limitar o alcance da campanha de Pesquisa.",
         tela_tabela(["Configuração", ""], [["Segmentação", "limita o alcance"], ["Observação", "só observa"]], destaque_linha=1, titulo="Ilustração genérica")),
  a_passo(1, "Abra os <span class='o'>públicos</span>",
          tela_tabela(["Menu", ""], [["Palavras-chave", "›"], ["Públicos", "✓"]], destaque_linha=1, titulo="Ilustração genérica do painel"),
          "Dentro da campanha de <b>Pesquisa</b>, vá até a área de públicos e escolha editar."),
  a_passo(2, "Escolha <span class='o'>Observação</span>",
          tela_tabela(["Opção", "O que faz"], [["Segmentação", "só mostra para o público"], ["Observação", "mostra para todos"]], destaque_linha=1, titulo="Ilustração · opções"),
          "Assim o anúncio continua aparecendo para <b>todo mundo</b> que busca."),
  a_passo(3, "Adicione <span class='o'>segmentos</span>",
          tela_tabela(["Segmento", ""], [["Interesse A", "✓"], ["Interesse B", "✓"]], destaque_linha=0, titulo="Ilustração · exemplos genéricos"),
          "Escolha segmentos ligados ao tema da oferta para <b>comparar</b> depois."),
  a_passo(4, "Compare com <span class='o'>calma</span>",
          tela_tabela(["Segmento", "Custo/conv."], [["Interesse A", "comparar"], ["Interesse B", "comparar"]], destaque_linha=0, titulo="Ilustração · sem dados reais"),
          "Só tire conclusões quando cada segmento tiver <b>volume de dados</b>."),
  cta("TUTORIAL")],

 # Sex 18/12 · E · Mito x Verdade — ser afiliado
 "2026-12-18_carrossel": [
  e_capa("<span class='o'>Mitos</span> sobre ser afiliado", "O que muda quando você entende como o modelo funciona."),
  e_par("Afiliado precisa ter produto próprio.", "Você promove o produto de outra pessoa e recebe comissão pelas vendas que indicar."),
  e_par("Precisa aparecer em vídeo para vender.", "No Google Ads, o anúncio aparece para quem já está buscando. Ninguém precisa ver seu rosto."),
  e_par("É só copiar o anúncio do produtor.", "Cada oferta tem regras próprias. Leia antes de anunciar e escreva o seu anúncio."),
  e_par("É dinheiro rápido.", "É um negócio: exige método, verba de teste e paciência para analisar números.", swipe=True),
  cta("MITO X VERDADE")],

 # Sáb 19/12 · C · Métrica — EPC
 "2026-12-19_carrossel": [
  c_capa("EPC", "Ganho por clique", ["comissões", "÷", "cliques"],
         "Mostra quanto, em média, <b>cada clique</b> trouxe de comissão."),
  c_texto("Como ler", "Compare o EPC com o <span class='o'>CPC</span>",
          "<p>Se cada clique custa mais do que trouxe de comissão, a conta não fecha. O EPC ajuda a enxergar isso.</p>"
          "<div class='box'><div class='lbl'>Exemplo · valores fictícios</div>$ 50 em comissões ÷ 100 cliques = <b>EPC $ 0,50</b></div>"),
  c_texto("Onde achar", "Junte os <span class='o'>dois lados</span>",
          "<p>Os <b>cliques</b> estão no Google Ads. As <b>comissões</b> estão na plataforma de afiliado. Coloque os dois na mesma planilha.</p>"),
  c_texto("Cuidado", "Pouco clique, EPC <span class='o'>enganoso</span>",
          "<p>Com poucos cliques, uma venda a mais ou a menos muda tudo. Leia o EPC em períodos com <b>volume</b>.</p>"
          "<div class='box'><div class='lbl'>Lembre</div>Métrica é bússola, <b>não promessa</b>.</div>"),
  cta("MÉTRICA DA SEMANA")],

 # Dom 20/12 · F · Frase
 "2026-12-20_imagem": [f_frase("O ano novo não muda a campanha sozinho. <i>O seu método muda.</i>")],

 # Seg 21/12 · D · Checklist — campanha no feriado
 "2026-12-21_carrossel": [
  d_capa("Feriados", "Checklist para deixar a campanha rodando no <i>feriado</i>", ["Verba diária conferida", "Alertas por e-mail", "Pagamento em dia", "… e mais 3"]),
  d_itens([("Verba diária conferida", "Um valor que você aceita gastar mesmo sem olhar todo dia."),
           ("Alertas por e-mail", "Avisos ligados para saber se algo foge do normal.")]),
  d_itens([("Pagamento em dia", "Forma de pagamento válida para a conta não parar."),
           ("Nada de mudança grande", "Evite alterar lances ou estrutura logo antes de sair.")], inicio=3),
  d_itens([("Foto do momento", "Anote os números atuais para comparar na volta."),
           ("Acesso no celular", "Aplicativo instalado para pausar se precisar.")], inicio=5),
  cta("CHECKLIST", lt=True)],

 # Ter 22/12 · B · Errado x Certo — controle da verba de teste
 "2026-12-22_carrossel": [
  b_capa("Verba de teste: <span class='o'>errado x certo</span>", "Escolhas que protegem o seu dinheiro enquanto você aprende."),
  b_par("O <span class='o'>limite</span>", "Começar sem um valor definido", "A verba vai sendo usada <b>sem critério</b>.",
        "Definir a verba de teste antes", "Você sabe <b>até onde</b> pode ir."),
  b_par("O <span class='o'>controle</span>", "Olhar só o painel do Google", "Você vê o custo, mas <b>não a comissão</b>.",
        "Custo e comissões na mesma planilha", "A conta mostra o <b>resultado real</b>."),
  b_par("A <span class='o'>decisão</span>", "Pausar no primeiro dia ruim", "Decisão tomada <b>no impulso</b>.",
        "Critério definido antes de começar", "Você decide com <b>dados</b>, não com ansiedade.",
        "Verba de teste é para <b>aprender</b>. Proteja ela com regras."),
  cta("ERRADO X CERTO")],

 # Qua 23/12 · A · Tutorial — Editor de relatórios
 "2026-12-23_carrossel": [
  a_capa("Monte um relatório com o <span class='o'>Editor de relatórios</span>", "Passo a passo para ver só os números que importam para você.",
         tela_tabela(["Etapa", ""], [["Escolher tabela", "✓"], ["Colunas", "✓"], ["Salvar", "—"]], destaque_linha=2, titulo="Ilustração genérica")),
  a_passo(1, "Abra o <span class='o'>editor</span>",
          tela_tabela(["Menu", ""], [["Relatórios", "›"], ["Relatórios personalizados", "✓"]], destaque_linha=1, titulo="Ilustração genérica do painel"),
          "Fica na área de <b>relatórios</b> da conta. Comece um relatório novo em tabela."),
  a_passo(2, "Escolha as <span class='o'>linhas</span>",
          tela_tabela(["Linhas", ""], [["Campanha", "✓"], ["Palavra-chave", "✓"]], destaque_linha=1, titulo="Ilustração · exemplos"),
          "Arraste o que você quer analisar, como <b>palavra-chave</b> ou campanha."),
  a_passo(3, "Adicione as <span class='o'>colunas</span>",
          tela_tabela(["Coluna", ""], [["Cliques", "✓"], ["Custo", "✓"], ["Conversões", "✓"]], destaque_linha=2, titulo="Ilustração · sem dados reais"),
          "Use só as métricas que ajudam você a <b>decidir</b>."),
  a_passo(4, "<span class='o'>Salve</span> e repita",
          tela_tabela(["Relatório", "Frequência"], [["Revisão semanal", "toda segunda"]], destaque_linha=0, titulo="Ilustração · exemplo"),
          "Salve o relatório para abrir o mesmo <b>formato</b> em toda revisão."),
  cta("TUTORIAL")],
}

ITENS_FRI = [("E-mail só para o negócio", "Separa os avisos da conta do resto da sua vida."),
             ("Forma de pagamento própria", "Um método em seu nome, só para os anúncios."),
             ("Planilha de controle pronta", "Custo e comissões anotados desde o primeiro dia.")]
ITENS_SUN = [("CTR caindo", "O anúncio chama menos atenção do que antes."),
             ("Título genérico", "Não repete o que a pessoa buscou."),
             ("Promessa vaga", "Não diz o que a pessoa vai encontrar na página.")]
ITENS_TUE = [("O que eu testei?", "Liste campanhas, ofertas e mudanças do ano."),
             ("O que os números ensinaram?", "Anote o que funcionou e o que não funcionou."),
             ("O que vou repetir ou parar?", "Transforme o aprendizado em plano para o próximo ano.")]

REELS = {
 # Qui 17/12 · G — ativa e sem impressões
 "2026-12-17_reel": [
  g_titulo("Diagnóstico", "Campanha ativa e <span class='o'>sem impressões</span>?"),
  g_tela("Confira o <span class='o'>status</span>", status_campanha("Qualificada · 0 impressões", "A campanha está ativa, mas o anúncio não está sendo exibido."),
         "Primeiro veja se anúncio e palavra estão aprovados."),
  g_tela("Olhe as <span class='o'>palavras-chave</span>", tela_tabela(["Palavra-chave", "Status"], [["palavra A", "pouco volume"], ["palavra B", "lance baixo"]], destaque_linha=0, titulo="Ilustração · exemplos"),
         "Pouco volume de busca ou lance baixo travam a exibição."),
  g_tela("Revise a <span class='o'>configuração</span>", tela_tabela(["Item", ""], [["Local", "✓"], ["Programação", "✓"], ["Pagamento", "✓"]], destaque_linha=1, titulo="Ilustração"),
         "Local, horário e pagamento também contam."),
  r_cta()],

 # Sex 18/12 · H — antes de criar a conta
 "2026-12-18_reel": [h_titulo("3 coisas para preparar antes de criar a sua <i>conta</i>")]
  + [h_lista("Antes de <i>começar</i>", ITENS_FRI, k) for k in range(3)] + [r_cta(lt=True)],

 # Sáb 19/12 · R (fallback G) — o que deixar de lado no começo
 "2026-12-19_reel": [
  g_titulo("Papo reto", "O que eu deixaria de lado no <span class='o'>começo</span>"),
  g_tela("Várias <span class='o'>ofertas</span>", tela_tabela(["Oferta", "Status"], [["Oferta 1", "Testando"], ["Outras", "Depois"]], destaque_linha=0, titulo="Ilustração"),
         "Uma oferta bem estudada ensina mais."),
  g_tela("Várias <span class='o'>plataformas</span>", g_kpis([("Foco", "Google Ads"), ("Campanha", "Pesquisa")], ativo=1),
         "Domine um canal antes de abrir outro."),
  g_tela("Ferramentas <span class='o'>pagas</span>", tela_tabela(["Ferramenta", "Custo"], [["Google Ads", "gratuita"], ["Planilha", "gratuita"]], destaque_linha=1, titulo="Ilustração"),
         "O básico gratuito já resolve muito."),
  r_cta()],

 # Dom 20/12 · H — anúncio precisa ser reescrito
 "2026-12-20_reel": [h_titulo("3 sinais de que o seu anúncio precisa ser <i>reescrito</i>")]
  + [h_lista("Fique de <i>olho</i>", ITENS_SUN, k) for k in range(3)] + [r_cta(lt=True)],

 # Seg 21/12 · G — dia e hora
 "2026-12-21_reel": [
  g_titulo("Relatórios", "Dia e hora: <span class='o'>quando</span> seus cliques convertem"),
  g_tela("Abra o <span class='o'>relatório</span>", tela_tabela(["Dia", "Cliques", "Conv."], [["Segunda", "—", "—"], ["Sábado", "—", "—"]], destaque_linha=0, titulo="Ilustração · sem dados reais"),
         "O painel mostra resultados por dia e por hora."),
  g_tela("Use o fuso <span class='o'>certo</span>", g_kpis([("Fuso da conta", "conferir"), ("País da campanha", "conferir")], ativo=0),
         "Horário da conta não é o horário do comprador."),
  g_tela("Ajuste <span class='o'>com cuidado</span>", tela_tabela(["Decisão", ""], [["Esperar volume", "✓"], ["Mudar aos poucos", "✓"]], destaque_linha=0, titulo="Ilustração"),
         "Poucos dados enganam. Espere o padrão aparecer."),
  r_cta()],

 # Ter 22/12 · R (fallback H) — fechar o ano
 "2026-12-22_reel": [h_titulo("3 perguntas para <i>fechar o ano</i> como afiliado")]
  + [h_lista("Retrospectiva", ITENS_TUE, k) for k in range(3)] + [r_cta(lt=True)],

 # Qua 23/12 · G — parâmetro de rastreamento
 "2026-12-23_reel": [
  g_titulo("Rastreamento", "Como saber qual <span class='o'>palavra-chave</span> vendeu"),
  g_tela("Parâmetro na <span class='o'>URL</span>", url_box("site.com/?tid={keyword}", "Exemplo genérico: o Google preenche a palavra-chave no link."),
         "Um código extra no link carrega a informação."),
  g_tela("A plataforma <span class='o'>registra</span>", tela_tabela(["Venda", "Código"], [["Venda 1", "palavra A"], ["Venda 2", "palavra B"]], destaque_linha=0, titulo="Ilustração · valores fictícios"),
         "Confira o nome do parâmetro aceito pela sua plataforma."),
  g_tela("Teste <span class='o'>antes</span>", tela_tabela(["Teste", ""], [["Clicar no link", "✓"], ["Ver o código chegar", "✓"]], destaque_linha=1, titulo="Ilustração"),
         "Garanta que o link funciona antes de anunciar."),
  r_cta()],
}

if __name__ == "__main__":
    for sid, slides in CARROSSEIS.items():
        (D / f"{sid}.json").write_text(json.dumps({"id": sid, "raw": True, "slides": slides}, ensure_ascii=False))
        print(sid, len(slides))
    for sid, scenes in REELS.items():
        k = 20.0 / sum(sc["dur"] for sc in scenes)  # ~20 s por Reel
        for sc in scenes: sc["dur"] = round(sc["dur"] * k, 2)
        (D / f"{sid}.json").write_text(json.dumps({"id": sid, "raw": True, "scenes": scenes}, ensure_ascii=False))
        print(sid, len(scenes), round(sum(s["dur"] for s in scenes), 1), "s")
