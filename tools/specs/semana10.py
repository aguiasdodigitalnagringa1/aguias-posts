"""Semana 10 (24/12 a 30/12/2026) — grade de séries (modelos A–H).
Gera os JSON em specs/. Carrosséis: python3 render.py specs/<id>.json <saida> · Reels: python3 reel.py specs/<id>.json <saida>"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from modelos import *  # noqa

D = pathlib.Path(__file__).parent


def codigo_box(rotulo, codigo, nota):
    """Ilustração genérica de um trecho de texto/código."""
    return ("<div class='card' style='padding:34px 36px'>"
            f"<div style='font-size:24px;color:#5f6368'>{rotulo} · ilustração</div>"
            f"<div style='font-size:34px;font-weight:600;margin:14px 0 10px;color:#202124;word-break:break-word'>{codigo}</div>"
            f"<div style='font-size:26px;color:#3c4043;line-height:1.45'>{nota}</div></div>")


CARROSSEIS = {
 # Qui 24/12 · A · Tutorial — lista compartilhada de negativas
 "2026-12-24_carrossel": [
  a_capa("Crie uma <span class='o'>lista única</span> de palavras negativas", "Passo a passo para usar a mesma lista em várias campanhas de Pesquisa.",
         tela_tabela(["Lista", "Campanhas"], [["Negativas gerais", "Campanha A, B e C"]], destaque_linha=0, titulo="Ilustração genérica")),
  a_passo(1, "Abra a <span class='o'>biblioteca</span>",
          tela_tabela(["Ferramentas", ""], [["Biblioteca compartilhada", "›"], ["Listas de negativas", "✓"]], destaque_linha=1, titulo="Ilustração genérica do painel"),
          "Em <b>Ferramentas</b>, procure a biblioteca compartilhada e as listas de palavras-chave negativas."),
  a_passo(2, "Crie e <span class='o'>dê um nome</span>",
          tela_tabela(["Nome da lista", "Uso"], [["Negativas gerais", "todas as campanhas"], ["Negativas · oferta A", "só uma oferta"]], destaque_linha=0, titulo="Ilustração · exemplos"),
          "Um nome claro evita aplicar a lista <b>errada</b> na campanha errada."),
  a_passo(3, "Adicione os <span class='o'>termos</span>",
          tela_tabela(["Termo", "Motivo"], [["free", "quer grátis"], ["jobs", "procura emprego"], ["login", "já é cliente"]], destaque_linha=0, titulo="Ilustração · exemplos genéricos"),
          "Coloque só o que <b>não serve para nenhuma</b> das campanhas que vão usar a lista."),
  a_passo(4, "<span class='o'>Aplique</span> nas campanhas",
          tela_tabela(["Campanha", "Lista aplicada"], [["Campanha A", "✓"], ["Campanha B", "✓"]], destaque_linha=1, titulo="Ilustração · sem dados reais"),
          "Depois, cada termo novo na lista vale para <b>todas</b> de uma vez."),
  cta("TUTORIAL")],

 # Sex 25/12 · E · Mito x Verdade — mercado gringo
 "2026-12-25_carrossel": [
  e_capa("<span class='o'>Mitos</span> sobre o mercado gringo", "O que costuma travar quem pensa em anunciar para outros países."),
  e_par("Preciso morar fora para vender lá fora.", "Você escolhe na campanha o país onde o anúncio aparece. Dá para trabalhar do Brasil."),
  e_par("Vou ter que enviar o produto.", "A entrega e o suporte ficam com o produtor. O afiliado cuida da divulgação."),
  e_par("País que fala inglês é tudo igual.", "Custo, concorrência e jeito de buscar mudam. Analise cada país separado."),
  e_par("Lá fora é mais fácil.", "O público é grande, e a concorrência também. O que pesa é método e teste.", swipe=True),
  cta("MITO X VERDADE")],

 # Sáb 26/12 · C · Métrica — AOV
 "2026-12-26_carrossel": [
  c_capa("AOV", "Valor médio do pedido", ["receita", "÷", "pedidos"],
         "Mostra quanto, em média, <b>cada comprador</b> gasta na oferta."),
  c_texto("Por que olhar", "Ele mexe na sua <span class='o'>comissão</span>",
          "<p>Quando a comissão é uma porcentagem da venda, um pedido maior gera uma comissão maior. Kits e ofertas extras costumam mudar esse valor.</p>"
          "<div class='box'><div class='lbl'>Exemplo · valores fictícios</div>$ 1.000 em vendas ÷ 10 pedidos = <b>AOV $ 100</b></div>"),
  c_texto("Onde achar", "Na página da <span class='o'>oferta</span>",
          "<p>Algumas plataformas de afiliado mostram o valor médio por venda. Se a sua não mostra, calcule com as <b>suas próprias vendas</b>.</p>"),
  c_texto("Cuidado", "Média não é <span class='o'>garantia</span>",
          "<p>O número da plataforma junta o tráfego de muita gente. O seu pode ser bem diferente. Use como ponto de partida e <b>confira com os seus dados</b>.</p>"
          "<div class='box'><div class='lbl'>Lembre</div>AOV alto com <b>poucas vendas</b> também pode não fechar a conta.</div>"),
  cta("MÉTRICA DA SEMANA")],

 # Dom 27/12 · F · Frase
 "2026-12-27_imagem": [f_frase("Quem confia só na memória repete o erro. <i>Quem anota aprende com ele.</i>")],

 # Seg 28/12 · D · Checklist — reativar campanha pausada
 "2026-12-28_carrossel": [
  d_capa("De volta", "Checklist para reativar uma campanha <i>pausada</i>", ["Oferta ainda no ar", "Link testado", "Motivo da pausa", "… e mais 3"]),
  d_itens([("Oferta ainda no ar", "Confira na plataforma se o produto continua ativo e se a comissão mudou."),
           ("Link testado", "Clique no seu link e veja se a página certa abre.")]),
  d_itens([("Motivo da pausa", "Releia por que você parou. O problema foi resolvido?"),
           ("Regras da oferta", "Veja se o produtor mudou o que é permitido nos anúncios.")], inicio=3),
  d_itens([("Verba de retorno", "Defina um limite diário, como se fosse um teste novo."),
           ("Data anotada", "Marque o dia da volta para separar o antes e o depois.")], inicio=5),
  cta("CHECKLIST", lt=True)],

 # Ter 29/12 · B · Errado x Certo — nomes
 "2026-12-29_carrossel": [
  b_capa("Nomes na conta: <span class='o'>errado x certo</span>", "Um padrão simples para achar tudo rápido quando a conta crescer."),
  b_par("A <span class='o'>campanha</span>", "“Campanha 1”", "Daqui a um mês, <b>ninguém lembra</b> o que é.",
        "“EUA | Oferta A | Pesquisa”", "País, oferta e tipo <b>na primeira olhada</b>."),
  b_par("O <span class='o'>grupo</span>", "“Grupo novo”", "Você precisa <b>abrir</b> para saber o que tem dentro.",
        "“Comparação”", "O nome já diz a <b>intenção</b> da busca."),
  b_par("O <span class='o'>teste</span>", "“Teste final 2”", "Não mostra <b>o que</b> mudou nem quando.",
        "“Título com preço | 29/12”", "Mostra a <b>mudança</b> e a data.",
        "Nome padronizado deixa filtro e relatório <b>mais fáceis</b> de usar."),
  cta("ERRADO X CERTO")],

 # Qua 30/12 · A · Tutorial — relatório de locais
 "2026-12-30_carrossel": [
  a_capa("Veja de <span class='o'>onde</span> vêm os seus cliques", "Passo a passo para ler o relatório de locais e excluir o que não serve.",
         tela_tabela(["Local", "Cliques"], [["Região A", "—"], ["Região B", "—"]], destaque_linha=0, titulo="Ilustração · sem dados reais")),
  a_passo(1, "Abra os <span class='o'>locais</span>",
          tela_tabela(["Menu", ""], [["Campanha", "›"], ["Locais", "✓"]], destaque_linha=1, titulo="Ilustração genérica do painel"),
          "Dentro da campanha de <b>Pesquisa</b>, procure a área de locais e o relatório."),
  a_passo(2, "Ajuste o <span class='o'>período</span>",
          tela_tabela(["Período", ""], [["Ontem", "pouco dado"], ["Últimas semanas", "✓"]], destaque_linha=1, titulo="Ilustração · exemplo"),
          "Use um período com <b>volume</b>. Um dia só não mostra padrão."),
  a_passo(3, "Compare <span class='o'>custo e conversão</span>",
          tela_tabela(["Local", "Custo", "Conv."], [["Região A", "comparar", "comparar"], ["Região B", "comparar", "comparar"]], destaque_linha=0, titulo="Ilustração · sem dados reais"),
          "Procure locais que <b>gastam</b> sem trazer resultado, e os que trazem."),
  a_passo(4, "<span class='o'>Exclua</span> com critério",
          tela_tabela(["Local", "Decisão"], [["Fora do país da oferta", "excluir"], ["Poucos cliques", "esperar"]], destaque_linha=0, titulo="Ilustração · exemplos"),
          "Exclua o que está <b>fora do alvo</b>. No resto, espere os dados."),
  cta("TUTORIAL")],
}

ITENS_FRI = [("Reler suas anotações", "O que você testou e o que ficou sem resposta."),
             ("Estudar uma oferta", "Leia a página de vendas com calma, sem criar campanha."),
             ("Listar ideias de teste", "Guarde para quando voltar. Sem mexer em nada hoje.")]
ITENS_SUN = [("Quanto gastou", "O custo da semana, direto do Google Ads."),
             ("Quanto voltou", "As comissões da semana, na plataforma de afiliado."),
             ("O que você mudou", "Uma linha por mudança, com a data.")]
ITENS_TUE = [("Testar com método", "Uma mudança por vez, com verba definida."),
             ("Revisar toda semana", "Dia e hora marcados, mesmo quando foi bem."),
             ("Anotar o que aprendeu", "Cada teste vira uma lição escrita.")]

REELS = {
 # Qui 24/12 · G — cliques inválidos
 "2026-12-24_reel": [
  g_titulo("Painel", "O que são <span class='o'>cliques inválidos</span>?"),
  g_tela("Cliques que <span class='o'>não contam</span>", tela_tabela(["Tipo", ""], [["Clique repetido", "filtrado"], ["Robô", "filtrado"]], destaque_linha=1, titulo="Ilustração · exemplos"),
         "Cliques acidentais, repetidos ou de robôs."),
  g_tela("O Google <span class='o'>filtra</span>", g_kpis([("Cliques", "—"), ("Cliques inválidos", "—")], ativo=1),
         "Os que o sistema detecta não são cobrados."),
  g_tela("Veja na <span class='o'>sua conta</span>", tela_tabela(["Colunas", ""], [["Cliques inválidos", "✓"], ["Taxa de inválidos", "✓"]], destaque_linha=0, titulo="Ilustração"),
         "Adicione a coluna e acompanhe sem pânico."),
  r_cta()],

 # Sex 25/12 · H — feriado
 "2026-12-25_reel": [h_titulo("3 coisas para fazer no feriado <i>sem mexer</i> na campanha")]
  + [h_lista("Feriado <i>tranquilo</i>", ITENS_FRI, k) for k in range(3)] + [r_cta(lt=True)],

 # Sáb 26/12 · R (fallback G) — quando trocar de oferta
 "2026-12-26_reel": [
  g_titulo("Papo reto", "Quando é hora de <span class='o'>trocar de oferta</span>?"),
  g_tela("O teste foi <span class='o'>até o fim</span>?", tela_tabela(["Verba de teste", ""], [["Definida antes", "✓"], ["Usada por completo", "?"]], destaque_linha=1, titulo="Ilustração"),
         "Trocar no meio do teste não ensina nada."),
  g_tela("O clique era <span class='o'>certo</span>?", tela_tabela(["Busca", "Intenção"], [["termo A", "curiosidade"], ["termo B", "compra"]], destaque_linha=1, titulo="Ilustração · exemplos"),
         "Às vezes o problema é a busca, não a oferta."),
  g_tela("A conta <span class='o'>fecha</span>?", g_kpis([("Comissão", "comparar"), ("Custo/venda", "comparar")], ativo=1),
         "Se não fecha depois dos ajustes, troque."),
  r_cta()],

 # Dom 27/12 · H — 3 números
 "2026-12-27_reel": [h_titulo("3 coisas para <i>anotar</i> toda semana")]
  + [h_lista("Na sua <i>planilha</i>", ITENS_SUN, k) for k in range(3)] + [r_cta(lt=True)],

 # Seg 28/12 · G — câmbio
 "2026-12-28_reel": [
  g_titulo("Contas em dia", "Gasta em real, recebe em <span class='o'>dólar</span>?"),
  g_tela("Duas <span class='o'>moedas</span>", g_kpis([("Custo", "R$"), ("Comissão", "US$")], ativo=1),
         "Comparar os dois direto engana."),
  g_tela("Converta <span class='o'>antes</span>", tela_tabela(["Item", "Moeda única"], [["Custo", "✓"], ["Comissão", "✓"]], destaque_linha=1, titulo="Ilustração"),
         "Passe tudo para a mesma moeda na planilha."),
  g_tela("Conte as <span class='o'>taxas</span>", tela_tabela(["Saída", ""], [["Câmbio", "anotar"], ["Saque", "anotar"], ["Impostos", "anotar"]], destaque_linha=0, titulo="Ilustração · exemplos"),
         "Câmbio, saque e impostos também são custo."),
  r_cta()],

 # Ter 29/12 · R (fallback H) — metas que dependem de você
 "2026-12-29_reel": [h_titulo("3 metas para 2027 que <i>dependem só de você</i>")]
  + [h_lista("Metas de <i>processo</i>", ITENS_TUE, k) for k in range(3)] + [r_cta(lt=True)],

 # Qua 30/12 · G — inserção dinâmica
 "2026-12-30_reel": [
  g_titulo("Anúncio", "O título que <span class='o'>muda</span> conforme a busca"),
  g_tela("Inserção <span class='o'>dinâmica</span>", codigo_box("Título", "{KeyWord:Texto padrão}", "O Google troca o trecho pela sua palavra-chave."),
         "Se não couber, aparece o texto padrão."),
  g_tela("Funciona <span class='o'>melhor</span>", tela_tabela(["Grupo", "Usar?"], [["Palavras parecidas", "✓"], ["Palavras misturadas", "✕"]], destaque_linha=0, titulo="Ilustração"),
         "Use em grupos com palavras bem parecidas."),
  g_tela("Tenha <span class='o'>cuidado</span>", tela_tabela(["Confira", ""], [["A frase faz sentido", "✓"], ["Sem marca proibida", "✓"]], destaque_linha=1, titulo="Ilustração"),
         "Leia cada combinação antes de ativar."),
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
