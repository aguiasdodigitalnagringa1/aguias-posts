"""Semana 8 (10/12 a 16/12/2026) — grade de séries (modelos A–H).
Gera os JSON em specs/. Carrosséis: python3 render.py specs/<id>.json <saida> · Reels: python3 reel.py specs/<id>.json <saida>"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from modelos import *  # noqa

D = pathlib.Path(__file__).parent


def status_campanha(status, motivo):
    """Ilustração genérica de status de campanha/estratégia."""
    return ("<div class='card' style='padding:34px 36px'>"
            "<div style='font-size:24px;color:#5f6368'>Status · ilustração</div>"
            f"<div style='font-size:40px;font-weight:600;margin:14px 0 10px;color:#202124'>{status}</div>"
            f"<div style='font-size:26px;color:#3c4043;line-height:1.45'>{motivo}</div></div>")


CARROSSEIS = {
 # Qui 10/12 · A · Tutorial — experimentos de campanha
 "2026-12-10_carrossel": [
  a_capa("Teste uma mudança com <span class='o'>experimentos</span>", "Passo a passo para testar sem mexer na campanha original.",
         tela_tabela(["Versão", "Tráfego"], [["Original", "50%"], ["Experimento", "50%"]], destaque_linha=1, titulo="Ilustração · valores de exemplo")),
  a_passo(1, "Abra os <span class='o'>experimentos</span>",
          tela_tabela(["Menu", ""], [["Campanhas", "›"], ["Experimentos", "✓"]], destaque_linha=1, titulo="Ilustração genérica do painel"),
          "Eles ficam no menu de <b>campanhas</b>. Escolha criar um experimento personalizado."),
  a_passo(2, "Mude <span class='o'>uma coisa só</span>",
          tela_tabela(["Original", "Experimento"], [["Lance atual", "Nova estratégia"], ["Resto igual", "Resto igual"]], destaque_linha=0, titulo="Ilustração · exemplo de teste"),
          "Se você mudar várias coisas, não vai saber <b>qual</b> fez diferença."),
  a_passo(3, "Divida o <span class='o'>tráfego</span>",
          tela_tabela(["Divisão", "Quando usar"], [["50% / 50%", "Comparação mais justa"], ["Menos no teste", "Mudança mais arriscada"]], destaque_linha=0, titulo="Ilustração · opções de exemplo"),
          "Defina datas de início e fim e deixe o teste <b>acumular dados</b>."),
  a_passo(4, "Leia e <span class='o'>decida</span>",
          tela_tabela(["Métrica", "Resultado"], [["Conversões", "comparar"], ["Custo/conv.", "comparar"]], destaque_linha=1, titulo="Ilustração · sem dados reais"),
          "Aplique a mudança só se ela se mostrar melhor com <b>volume suficiente</b>."),
  cta("TUTORIAL")],

 # Sex 11/12 · E · Mito x Verdade — concorrência
 "2026-12-11_carrossel": [
  e_capa("<span class='o'>Mitos</span> sobre concorrência no Google Ads", "O que muda quando outros anunciantes disputam a mesma busca."),
  e_par("Se tem concorrência, não dá para entrar.", "Concorrência costuma indicar que existe procura. O que importa é como você se diferencia."),
  e_par("Quem paga mais sempre aparece primeiro.", "A posição depende do lance e também da qualidade e relevância do anúncio."),
  e_par("Dá para ver quanto o concorrente gasta.", "Você vê os anúncios e alguns dados do leilão, não a verba de ninguém."),
  e_par("Nicho sem concorrente é oportunidade garantida.", "Às vezes ninguém anuncia porque quase ninguém procura. Confira a demanda.", swipe=True),
  cta("MITO X VERDADE")],

 # Sáb 12/12 · C · Métrica — CTR
 "2026-12-12_carrossel": [
  c_capa("CTR", "Taxa de cliques", ["cliques", "÷", "impressões"],
         "Mostra quantas pessoas <b>clicaram</b> entre as que viram o anúncio."),
  c_texto("Como ler", "O anúncio <span class='o'>chama</span> quem buscou?",
          "<p>CTR alto indica que o anúncio conversa com a busca. CTR baixo indica que a pessoa viu e não se interessou.</p>"
          "<div class='box'><div class='lbl'>Exemplo · valores fictícios</div>40 cliques ÷ 1.000 impressões = <b>CTR 4%</b></div>"),
  c_texto("Onde agir", "Três pontos que <span class='o'>mexem</span> no CTR",
          "<p><b>Palavra-chave</b> alinhada à intenção, <b>título</b> que repete a busca e <b>recursos de anúncio</b> que ocupam mais espaço.</p>"),
  c_texto("Cuidado", "CTR alto <span class='o'>sozinho</span> não paga a conta",
          "<p>Muitos cliques de curiosos podem aumentar o custo sem trazer vendas. Leia o CTR junto com a <b>taxa de conversão</b>.</p>"
          "<div class='box'><div class='lbl'>Lembre</div>Métrica é bússola, <b>não promessa</b>.</div>"),
  cta("MÉTRICA DA SEMANA")],

 # Dom 13/12 · F · Frase
 "2026-12-13_imagem": [f_frase("Sua campanha não precisa ser perfeita. <i>Precisa ser medida.</i>")],

 # Seg 14/12 · D · Checklist — começar janeiro organizado
 "2026-12-14_carrossel": [
  d_capa("Planejamento", "Checklist para começar <i>janeiro</i> organizado", ["Metas de aprendizado", "Verba de teste definida", "Planilha de controle", "… e mais 3"]),
  d_itens([("Metas de aprendizado", "O que você quer dominar no próximo mês, não quanto quer ganhar."),
           ("Verba de teste definida", "Um valor que você pode usar para aprender sem aperto.")]),
  d_itens([("Planilha de controle", "Custo, comissões e anotações no mesmo lugar."),
           ("Ofertas para estudar", "Uma lista curta para analisar com calma.")], inicio=3),
  d_itens([("Rotina de revisão", "Dia e horário fixos para olhar os números."),
           ("Conta em ordem", "Acessos, pagamento e conversões conferidos.")], inicio=5),
  cta("CHECKLIST", lt=True)],

 # Ter 15/12 · B · Errado x Certo — escolha de palavras-chave
 "2026-12-15_carrossel": [
  b_capa("Palavras-chave: <span class='o'>errado x certo</span>", "Escolhas que decidem quem vê o seu anúncio."),
  b_par("A <span class='o'>intenção</span>", "“[produto]” sozinho e amplo", "Atrai quem só quer saber o que é, sem <b>decisão</b> à vista.",
        "“[produto] review” / “[produto] price”", "Busca de quem está <b>comparando</b> antes de comprar."),
  b_par("Os <span class='o'>grupos</span>", "Tudo no mesmo grupo", "Anúncio genérico para buscas <b>diferentes</b>.",
        "Um grupo por tipo de busca", "Cada anúncio responde a <b>uma intenção</b>."),
  b_par("As <span class='o'>buscas erradas</span>", "Deixar “free” e “download” abertos", "Cliques de quem <b>não quer</b> comprar.",
        "Negativar desde o início", "A verba vai para quem tem <b>interesse real</b>.",
        "Palavra-chave boa é a que traz o clique de quem está <b>perto da decisão</b>."),
  cta("ERRADO X CERTO")],

 # Qua 16/12 · A · Tutorial — Google Ads Editor
 "2026-12-16_carrossel": [
  a_capa("Edite em lote com o <span class='o'>Google Ads Editor</span>", "Passo a passo para fazer várias alterações de uma vez, com revisão antes de publicar.",
         tela_tabela(["Etapa", ""], [["Baixar", "✓"], ["Editar", "✓"], ["Publicar", "—"]], destaque_linha=2, titulo="Ilustração genérica")),
  a_passo(1, "Baixe a <span class='o'>conta</span>",
          tela_tabela(["Conta", "Status"], [["Sua conta", "Baixar alterações recentes"]], destaque_linha=0, titulo="Ilustração genérica do programa"),
          "O Editor é um programa gratuito do Google para computador. Comece trazendo a versão <b>atual</b> da conta."),
  a_passo(2, "Faça as <span class='o'>alterações</span>",
          tela_tabela(["Item", "Alteração"], [["Títulos", "Editar em lote"], ["Negativas", "Adicionar lista"]], destaque_linha=1, titulo="Ilustração · exemplos"),
          "Você edita off-line: nada vai para o ar <b>até você publicar</b>."),
  a_passo(3, "Revise os <span class='o'>avisos</span>",
          tela_tabela(["Verificação", ""], [["Erros", "0"], ["Avisos", "revisar"]], destaque_linha=1, titulo="Ilustração · valores fictícios"),
          "Use a verificação de alterações para pegar <b>erros</b> antes de enviar."),
  a_passo(4, "<span class='o'>Publique</span> e anote",
          tela_tabela(["Data", "O que mudou"], [["Hoje", "Títulos + negativas"]], destaque_linha=0, titulo="Ilustração · anotações de exemplo"),
          "Envie as alterações e registre <b>o que mudou</b> no seu diário de campanha."),
  cta("TUTORIAL")],
}

ITENS_FRI = [("A promessa bate com o seu anúncio", "Seu anúncio não pode prometer o que a página não diz."),
             ("Idioma e moeda do país", "A página precisa falar com quem você vai atingir."),
             ("Funciona bem no celular", "Abra no celular e veja se carrega e se é fácil de ler.")]
ITENS_SUN = [("Termos sem relação", "Os termos de pesquisa fogem do assunto do produto."),
             ("Cliques baratos, zero conversões", "Muito curioso entrando e pouca intenção."),
             ("CTR baixo", "O anúncio aparece para quem não procura aquilo.")]
ITENS_TUE = [("A verba não se divide", "Todo o teste se concentra em um mercado."),
             ("Você aprende o público", "Idioma, horários e jeito de buscar de um país só."),
             ("A análise fica clara", "Sem números de países diferentes misturados.")]

REELS = {
 # Qui 10/12 · G — status Aprendendo
 "2026-12-10_reel": [
  g_titulo("Lances", "Status <span class='o'>“Aprendendo”</span>: o que fazer?"),
  g_tela("O que <span class='o'>significa</span>", status_campanha("Aprendendo", "A estratégia de lances está se ajustando depois de uma mudança."),
         "O Google está calibrando os lances."),
  g_tela("Quando <span class='o'>aparece</span>", tela_tabela(["Mudança", ""], [["Campanha nova", "✓"], ["Nova estratégia de lances", "✓"], ["Meta alterada", "✓"]], destaque_linha=1, titulo="Ilustração"),
         "Depois de mudanças na estratégia ou na meta."),
  g_tela("O que <span class='o'>fazer</span>", g_kpis([("Alterações", "evitar"), ("Dados", "acumulando")], ativo=0),
         "Evite novas mudanças e acompanhe com calma."),
  r_cta()],

 # Sex 11/12 · H — página de vendas do produtor
 "2026-12-11_reel": [h_titulo("3 coisas para olhar na <i>página de vendas</i> antes de anunciar")]
  + [h_lista("Antes do <i>anúncio</i>", ITENS_FRI, k) for k in range(3)] + [r_cta(lt=True)],

 # Sáb 12/12 · R (fallback G) — se eu começasse hoje
 "2026-12-12_reel": [
  g_titulo("Papo reto", "Se eu começasse hoje no <span class='o'>Google Ads</span>"),
  g_tela("Definiria o <span class='o'>limite</span>", g_kpis([("Verba de teste", "definida"), ("Limite", "respeitado")], ativo=0),
         "Antes de tudo, quanto posso usar para aprender."),
  g_tela("Uma campanha <span class='o'>por vez</span>", tela_tabela(["Campanha", "Status"], [["Campanha 1", "Ativa"], ["Outras", "Depois"]], destaque_linha=0, titulo="Ilustração"),
         "Foco total até entender os números."),
  g_tela("Anotaria <span class='o'>tudo</span>", tela_tabela(["Data", "O que mudou"], [["Dia 1", "Campanha no ar"], ["Dia 8", "Negativas novas"]], destaque_linha=1, titulo="Ilustração · anotações de exemplo"),
         "O histórico vira o seu professor."),
  r_cta()],

 # Dom 13/12 · H — palavra ampla demais
 "2026-12-13_reel": [h_titulo("3 sinais de que a palavra-chave está <i>ampla demais</i>")]
  + [h_lista("Fique de <i>olho</i>", ITENS_SUN, k) for k in range(3)] + [r_cta(lt=True)],

 # Seg 14/12 · G — limitada pelo orçamento
 "2026-12-14_reel": [
  g_titulo("Orçamento", "Status <span class='o'>“limitada pelo orçamento”</span>"),
  g_tela("O que <span class='o'>significa</span>", status_campanha("Limitada pelo orçamento", "A campanha poderia aparecer mais vezes se tivesse mais verba diária."),
         "Tem mais busca do que a sua verba cobre."),
  g_tela("Não é <span class='o'>ordem</span> de aumentar", g_kpis([("Conversões", "?"), ("Custo/conv.", "?")], ativo=1),
         "Primeiro veja se a campanha dá resultado."),
  g_tela("Outras <span class='o'>saídas</span>", tela_tabela(["Opção", ""], [["Negativar termos ruins", "✓"], ["Focar nas melhores palavras", "✓"]], destaque_linha=0, titulo="Ilustração"),
         "Gaste melhor antes de gastar mais."),
  r_cta()],

 # Ter 15/12 · R (fallback H) — um país só
 "2026-12-15_reel": [h_titulo("3 motivos para começar por <i>um país só</i>")]
  + [h_lista("Mercado <i>gringo</i>", ITENS_TUE, k) for k in range(3)] + [r_cta(lt=True)],

 # Qua 16/12 · G — dispositivos
 "2026-12-16_reel": [
  g_titulo("Segmentação", "Celular x computador: <span class='o'>onde olhar</span>"),
  g_tela("Abra os <span class='o'>dispositivos</span>", tela_tabela(["Dispositivo", "Cliques", "Conv."], [["Celulares", "—", "—"], ["Computadores", "—", "—"], ["Tablets", "—", "—"]], destaque_linha=0, titulo="Ilustração · sem dados reais"),
         "O painel separa o desempenho por aparelho."),
  g_tela("Compare o <span class='o'>custo por conversão</span>", g_kpis([("Celular", "custo/conv."), ("Computador", "custo/conv.")], ativo=0),
         "Diferenças grandes merecem atenção."),
  g_tela("Confira a <span class='o'>página</span>", tela_tabela(["Teste", ""], [["Abrir no celular", "✓"], ["Tempo de carregamento", "✓"]], destaque_linha=0, titulo="Ilustração"),
         "Às vezes o problema está na página, não no anúncio."),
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
