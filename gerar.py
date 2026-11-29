# Gera as páginas da Central de guias NexumCell a partir do conteúdo abaixo.
# Uso: python3 gerar.py   (gera index.html, guia-do-vendedor.html, resolve-rapido.html, faq.html e codigos.html)
import json, html, os

CENTRAL = '(45) 99965-2260'
WA = 'https://wa.me/5545999652260'
URL = {'vendedor': 'https://nexumrh.github.io/vendedor/', 'gerente': 'https://nexumrh.github.io/gerente/',
       'cliente': 'https://nexumrh.github.io/cliente/', 'seja': 'https://nexumrh.github.io/cliente/seja-cliente.html'}
IMG = 'assets/img/'
MENU = [('index.html', 'Início'), ('guia-do-vendedor.html', 'Guia do Vendedor'), ('resolve-rapido.html', 'Resolve Rápido'),
        ('faq.html', 'Perguntas frequentes'), ('codigos.html', 'Códigos de erro')]
ICS = {
 'livro': '<path d="M4 4.5A2.5 2.5 0 0 1 6.5 2H20v17H6.5A2.5 2.5 0 0 0 4 21.5z"/><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20v5H6.5A2.5 2.5 0 0 1 4 19.5z"/>',
 'raio': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 'duvida': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7"/><path d="M12 17h.01"/>',
 'codigo': '<path d="M12 9v4M12 17h.01"/><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/>',
 'busca': '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 'cima': '<path d="m6 15 6-6 6 6"/>',
}
svg = lambda k, w=20: f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICS[k]}</svg>'

def pagina(arq, titulo, k, h1, sub, corpo, busca_ph, global_=False):
    menu = ''.join(f'<a href="{u}" class="{"on" if u == arq else ""}">{t}</a>' for u, t in MENU)
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo} · NexumCell</title><meta name="description" content="{html.escape(sub)}">
<link rel="stylesheet" href="assets/estilo.css"></head>
<body{' data-global="1"' if global_ else ''}>
<header class="topo"><div class="in"><a class="marca" href="index.html">NEXUM<span>CENTRAL DE GUIAS</span></a><nav class="menu">{menu}</nav></div></header>
<div class="capa" id="topo"><div class="in"><div class="k">{k}</div><h1>{h1}</h1><p>{sub}</p>
<label class="busca">{svg('busca')}<input id="q" type="search" placeholder="{busca_ph}" autocomplete="off"></label></div></div>
<main class="pag">{corpo}<div id="vazio" class="cartao vazio oculto">Nada encontrado com essa palavra. Tente outra ou veja o <a href="resolve-rapido.html">Resolve Rápido</a>.</div></main>
<div class="rodape">NexumCell · Central de atendimento <a href="{WA}" target="_blank" rel="noopener">{CENTRAL}</a> · Dúvidas no sistema: botão de chat no canto da tela do portal</div>
<a class="subir" href="#topo" aria-label="Voltar ao topo">{svg('cima')}</a>
<script src="assets/guia.js"></script></body></html>'''

def fig(img, leg): return f'<figure class="fig"><img src="{IMG}{img}" alt="{html.escape(leg)}" loading="lazy"><figcaption>{leg}</figcaption></figure>'
def lista(tipo, itens): return f'<ul class="lista {tipo}">' + ''.join(f'<li>{i}</li>' for i in itens) + '</ul>'
def passos(itens): return '<ol class="passos">' + ''.join(f'<li><b>{t}</b>{x}</li>' for t, x in itens) + '</ol>'
def aviso(tipo, t, x): return f'<div class="aviso {tipo}"><b class="t">{t}</b>{x}</div>'
def teste(p, r): return f'<details class="teste"><summary>Teste rápido: {p}</summary><p>{r}</p></details>'

# =========================================================== GUIA DO VENDEDOR
GV = [
 ('regras', 'Regras de ouro', '1 min', 'O que suspende o acesso na hora', [
   aviso('ruim', 'Suspensão imediata', 'Qualquer um dos itens abaixo bloqueia o seu acesso e pode bloquear a loja inteira. Não existe exceção.'),
   lista('nao', ['Fazer a venda fora da loja ou em notebook que não é o autorizado.',
     'Colocar o seu telefone, o de colega ou o da loja no cadastro do cliente.',
     'Entregar o aparelho antes de a trava aparecer como <b>confirmada</b> (caixa verde).',
     'Entregar o aparelho sem receber a entrada.',
     'Aceitar documento que não é o original (foto de foto, cópia, print ou documento de outra pessoa).',
     'Instalar a trava em aparelho diferente do IMEI informado na venda.',
     'Receber parcela em dinheiro ou em conta pessoal. O cliente paga somente pelos canais oficiais da NexumCell.']),
   lista('sim', ['Toda venda dentro da loja, no notebook autorizado, com o cliente presente (ou pela Venda a distância).',
     'Documento original nas mãos do cliente e biometria feita na hora.',
     'Dois telefones do próprio cliente.']),
   teste('o cliente esqueceu o celular e pediu para cadastrar o seu número. Pode?', 'Não. O telefone do vendedor ou da loja no cadastro é tratado como fraude e suspende o acesso (código 413). Peça um número do próprio cliente ou de alguém da família dele como referência.')]),
 ('antes', 'Antes de começar a vender', '2 min', 'Login, treinamento, notebook e QR do rosto', [
   passos([('Entre com o seu ID e a senha', f'Pelo portal do vendedor: <a href="{URL["vendedor"]}">{URL["vendedor"]}</a>. No primeiro acesso o sistema pede para trocar a senha.'),
     ('Conclua o treinamento obrigatório', 'As vendas só liberam depois de terminar os módulos obrigatórios da aba Treinamento.'),
     ('Cadastre o notebook da loja', 'Em <b>Meu notebook</b>, dentro da loja, toque em Cadastrar com a localização da loja. O suporte aprova. Depois de aprovado, o item sai do menu e, uma vez por dia, o sistema pergunta se o notebook está na loja.'),
     ('Leia o QR do notebook com o seu celular', 'Na primeira venda do dia aparece um QR Code no notebook. Leia com o celular, faça a confirmação do rosto e as vendas ficam liberadas por 5 horas.')]),
   fig('s_qr.webp', 'QR do notebook: leia com o celular para confirmar que é você vendendo'),
   aviso('atn', 'Atenção', 'O QR é pessoal. Se aparecer "Este QR é de outra pessoa", entre no celular com o seu próprio ID.'),
   teste('o notebook pergunta "Este notebook está dentro da loja agora?" e ele está. O que fazer?', 'Toque em <b>Sim, está na loja</b>. A confirmação é diária. Só toque em "Não" se o notebook saiu da loja: as vendas nele são bloqueadas na hora.')]),
 ('quem', 'Quem pode comprar', '1 min', 'Idade, documentos e regras do CPF', [
   lista('sim', ['Ter de 18 a 75 anos.', 'Documento original com foto: RG, nova carteira de identidade, CNH ou RNE.',
     'Dois telefones do próprio cliente, diferentes entre si.', 'Renda que comporte a parcela.', 'Estar na loja ou usar a Venda a distância.']),
   lista('nao', ['Mais de um aparelho financiado em aberto no mesmo CPF (código 409).', 'CPF ou telefone na lista de bloqueio (código 410).',
     'Proposta já em andamento para o mesmo CPF (código 412): continue a que existe.']),
   '<h3>Foto do documento</h3>',
   '<div class="figs">' + fig('doc_ok.webp', 'Certo: inteiro, nítido e sem reflexo') + fig('doc_borrado.webp', 'Errado: borrado') + fig('doc_reflexo.webp', 'Errado: reflexo') + fig('doc_cortado.webp', 'Errado: cortado') + fig('doc_tela.webp', 'Errado: foto de tela ou de cópia') + '</div>']),
 ('venda', 'Passo a passo da venda', '2 min', 'Os 8 passos, do documento à trava', [
   passos([('Documento', 'Escolha o tipo, fotografe frente e verso e toque em Ler documento com IA. Confira campo por campo.'),
     ('Biometria facial', 'O cliente sem óculos escuros e sem boné, em lugar claro. Siga as instruções da câmera: olhar, virar o rosto e sorrir.'),
     ('Contato e renda', 'Dois telefones do cliente, CEP, número da casa, profissão e renda mensal.'),
     ('Análise', 'Toque em Enviar para análise e aguarde nesta tela: o resultado aparece sozinho.'),
     ('Aparelho', 'Escolha o modelo do estoque da loja e informe o IMEI do aparelho que vai ser entregue, a entrada e as parcelas.'),
     ('Contrato', 'Leia com o cliente os pontos principais. Ele assina com o dedo na tela ou no próprio celular pelo link.'),
     ('Entrada', 'Receba a entrada e registre a forma de pagamento e o comprovante.'),
     ('Trava', 'Instale a trava e aguarde a caixa verde de trava confirmada. Só então a venda está concluída.')]),
   '<div class="figs">' + ''.join(fig(f'venda-{i}.jpg', t) for i, t in enumerate(['Os 8 passos da venda', 'Biometria facial', 'Contato e renda', 'Proposta aprovada', 'Escolha do aparelho', 'Contrato', 'Entrada', 'Concluir a venda'], 1)) + '</div>',
   aviso('info', 'Protocolo da venda', 'Toda venda tem um protocolo no formato <b>V + data + número</b> (ex.: V261129-123). Ele aparece na ficha da venda. Informe esse protocolo sempre que falar com o suporte sobre a venda.'),
   teste('o sistema mostrou "Este celular tem um contrato ativo". O que significa?', 'O IMEI digitado já está ligado a outro contrato em aberto. Confira se digitou o IMEI certo. Aparelho com contrato ativo não pode ser vendido de novo nem voltar ao estoque.')]),
 ('analise', 'Análise de crédito', '1 min', 'Aprovação, contraproposta e reprovação', [
   lista('info', ['O resultado aparece sozinho na tela da venda, normalmente em poucos minutos.',
     'Quando o sistema aprova, o limite pré-aprovado fica entre <b>R$ 1.700 e R$ 4.000</b>.',
     '<b>Contraproposta</b>: aprovado com entrada maior ou valor financiado menor. Ofereça as condições ao cliente.',
     'Reprovado: não insista e não tente de novo com outros dados. O parecer fica com a NexumCell.']),
   fig('v_p4_ok.webp', 'Proposta aprovada: siga para escolher o aparelho'),
   teste('o cliente foi aprovado com entrada mínima de 45%. Pode baixar a entrada?', 'Não. A entrada mínima da contraproposta é obrigatória. O sistema não aceita valor menor.')]),
 ('contrato', 'Contrato e assinatura', '1 min', 'Na loja ou no celular do cliente', [
   passos([('Leia os pontos principais', 'Valor, número e valor das parcelas, juros, entrada, a trava do aparelho (cláusula 5) e os dados pessoais (cláusula 6).'),
     ('Marque os aceites', 'Só depois que o cliente confirmar que leu e concorda.'),
     ('Assinatura', 'Com o dedo na tela da loja, ou pelo link no celular do cliente, que vale por 24 horas.')]),
   aviso('info', 'Link de assinatura vencido?', 'O suporte reenvia pelo CRM, pelo protocolo da venda. A venda continua de onde parou.'),
   fig('venda-6.jpg', 'Contrato e aceites do cliente')]),
 ('trava', 'Instalar a trava sem erro', '2 min', 'Pelo QR Code ou pelo computador', [
   passos([('Restaure o aparelho de fábrica', 'Configurações → Sistema → Redefinir → Apagar tudo.'),
     ('Toque 6 vezes na tela de boas-vindas', 'Na primeira tela, toque seis vezes no mesmo ponto até abrir a câmera do QR Code.'),
     ('Conecte no Wi-Fi e leia o QR', 'O aparelho baixa e instala o app NexumCell sozinho.'),
     ('Aguarde a confirmação', 'Abra o app NexumCell uma vez. A tela da venda fica verde: trava instalada e confirmada.')]),
   '<div class="figs">' + ''.join(fig(f'trava-{i}.jpg', t) for i, t in enumerate(['Instalação pelo QR Code', 'Se o QR não funcionar', 'Instalar pelo computador', 'Trava confirmada', 'Confira e entregue'], 1)) + '</div>',
   aviso('atn', 'QR não funcionou?', 'Use <b>Instalar pelo computador</b>, com cabo USB de dados e a depuração USB ligada. Veja o <a href="resolve-rapido.html#trava">Resolve Rápido</a>.'),
   teste('a trava subiu, mas a caixa ainda não ficou verde. Posso entregar?', 'Não. Conecte o aparelho na internet, abra o app NexumCell uma vez e espere a confirmação. Sem a caixa verde a venda não está concluída.')]),
 ('distancia', 'Venda a distância e entrega', '1 min', 'O cliente envia tudo pelo celular dele', [
   passos([('Crie o link', 'Em Venda a distância e entrega, informe o WhatsApp do cliente e escolha retirada na loja ou entrega no endereço.'),
     ('O cliente envia', 'Documento, selfie com prova de vida e dados, pelo link (vale 7 dias). A proposta cai sozinha na análise.'),
     ('Resultado', 'O cliente vê a aprovação na própria página da proposta. Você acompanha em Venda a distância e entrega.'),
     ('Entrega', 'Na entrega, a trava é instalada antes de o aparelho ficar com o cliente.')]),
   aviso('ruim', 'Nunca', 'Nunca deixe o aparelho com o cliente sem a trava instalada e confirmada.')]),
 ('pagamento', 'Pagamento, bloqueio e liberação', '2 min', 'Como o cliente paga e o que acontece no atraso', [
   lista('info', ['O cliente paga pelo app NexumCell (Parcelas → Pagar com PIX) ou pelo WhatsApp da central, que manda o QR Code e o código PIX.',
     'Pagando até o vencimento, o cliente tem desconto na parcela.',
     'Passada a tolerância, o aparelho é bloqueado. As chamadas de emergência continuam funcionando.',
     'Pagou pelo PIX oficial: o aparelho libera sozinho em até 1 minuto, com internet.',
     'Travado e sem outro celular para pagar: pelo WhatsApp da central, opção 5, libera 20 minutos para pagar (até 2 vezes por parcela).',
     'Atraso: renegociação pelo WhatsApp, opção 4, ou pelo app (acordo do atraso).']),
   '<div class="figs">' + ''.join(fig(f'pagar-{i}.jpg', t) for i, t in enumerate(['Entre no app', 'Pagar com PIX', 'Copiar código PIX', 'Pague no banco', 'Pagamento confirmado', 'Faturas'], 1)) + '</div>',
   teste('o cliente pagou em dinheiro na loja. Pode?', 'Não. O pagamento é só pelos canais oficiais (PIX do app ou do WhatsApp da central). Pagamento a terceiros não quita a parcela.')]),
 ('cancelar', 'Cancelar, trocar e devolver', '1 min', 'Prazos e quem faz', [
   lista('info', ['<b>Troca por defeito</b>: em até 7 dias da compra, com caixa e acessórios. Depois disso, garantia legal de 90 dias pela assistência.',
     '<b>Venda a distância</b>: o cliente pode desistir em até 7 dias do recebimento (art. 49 do CDC).',
     '<b>Venda com problema</b> (não conseguiu concluir, dado errado): peça ao suporte o cancelamento pelo <b>protocolo da venda</b>. O aparelho volta ao estoque.',
     'Venda cancelada depois do repasse à loja gera <b>estorno</b>: a loja devolve o valor ou ele é descontado do próximo repasse.']),
   lista('nao', ['Arrependimento depois de usar o aparelho na loja não é motivo de cancelamento.'])]),
 ('ajuda', 'Onde pedir ajuda', '1 min', 'Canais e o que levar', [
   '<div class="canais">'
   f'<div class="canal"><b>Chat do portal</b><small>Botão azul no canto da tela. Primeiro passo para qualquer dúvida no sistema.</small></div>'
   f'<div class="canal"><b>WhatsApp da central</b><small><a href="{WA}">{CENTRAL}</a> · atendimento ao cliente, PIX, contrato e renegociação.</small></div>'
   f'<div class="canal"><b>Resolve Rápido</b><small><a href="resolve-rapido.html">Soluções dos problemas mais comuns</a>, passo a passo.</small></div>'
   f'<div class="canal"><b>Códigos de erro</b><small><a href="codigos.html">O que cada código significa</a> e o que fazer.</small></div></div>',
   aviso('info', 'Leve sempre', 'O <b>protocolo</b> (da venda ou do atendimento) e o <b>código do erro</b> que apareceu na tela. Com eles o suporte localiza tudo o que foi feito.')]),
]

def gerar_gv():
    idx = '<div class="cartao"><h2 style="margin:0 0 12px;font-size:18px;color:var(--navy)">Assuntos</h2><div class="indice">' + ''.join(
        f'<a href="#{i}"><span class="n">{n}</span><span><b>{t}</b><small>{s} · {m} de leitura</small></span></a>' for n, (i, t, m, s, _) in enumerate(GV, 1)) + '</div></div>'
    secs = ''.join(f'<section class="cartao assunto" id="{i}" data-busca><div class="cab"><small>Assunto {n} de {len(GV)} · {m}</small><a href="#topo">Voltar ao índice</a></div><h2>{t}</h2>{"".join(c)}</section>'
                   for n, (i, t, m, s, c) in enumerate(GV, 1))
    return pagina('guia-do-vendedor.html', 'Guia do Vendedor', 'Guia do Vendedor', 'Vender certo, do primeiro acesso à trava confirmada',
                  'Tudo o que o vendedor e o gerente precisam saber para vender sem erro: regras, passo a passo, contrato, trava, pagamento e onde pedir ajuda.', idx + secs, 'Buscar no guia (ex.: trava, documento, entrada)')

# =========================================================== RESOLVE RÁPIDO
RR = [
 ('onde', 'Onde peço cada coisa', 'Qual canal resolve cada assunto', [
   '<table class="tabela"><tr><th>Assunto</th><th>Onde resolver</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in [
     ('Dúvida ou erro no sistema', 'Chat do portal (botão azul)'), ('PIX, segunda via, contrato em PDF do cliente', f'WhatsApp da central {CENTRAL}, opções 1 e 2'),
     ('Aparelho travado', 'WhatsApp da central, opção 5 (libera 20 min para pagar)'), ('Renegociar atraso', 'WhatsApp da central, opção 4, ou app do cliente'),
     ('Cancelar venda com problema', 'Suporte, pelo protocolo da venda'), ('Link de assinatura vencido', 'Suporte reenvia pelo CRM'),
     ('Acesso ou loja desativada', 'Vendedor: gerente da loja · Gerente: chat da tela de bloqueio'), ('Roubo, furto ou perda', 'WhatsApp da central, opção 7')]) + '</table>']),
 ('pagou', 'Cliente pagou e continua bloqueado', 'A liberação é automática quando o pagamento é registrado', [
   passos([('Ligue a internet do aparelho', 'Wi-Fi ou dados móveis. Sem internet o aparelho não recebe a liberação.'),
     ('Abra o app NexumCell uma vez', 'A liberação chega em até 1 minuto depois do pagamento pelo PIX oficial.'),
     ('Pagou por outro meio?', 'Mande a foto do comprovante no WhatsApp da central. O sistema confere e libera enquanto o financeiro dá baixa.')]),
   aviso('atn', 'Atenção', 'Pagamento feito a terceiros, ao vendedor ou em conta que não é a oficial não quita a parcela.')]),
 ('liberar', 'Liberar o aparelho para o cliente pagar', 'Travado e sem outro celular para pagar', [
   passos([('WhatsApp da central', f'O cliente manda mensagem para {CENTRAL} e se identifica com CPF e data de nascimento.'),
     ('Opção 5', 'Celular travado: libera por 20 minutos para pagar. Até 2 vezes por parcela.'),
     ('Opção 1', 'Recebe o QR Code e o código PIX da parcela e paga na hora.')])]),
 ('boleto', 'PIX, contrato em PDF e extrato', 'O cliente recebe tudo como arquivo no WhatsApp', [
   lista('info', ['<b>Opção 1</b>: QR Code + código Pix Copia e Cola + extrato das parcelas em PDF.',
     '<b>Opção 2</b>: contrato assinado em PDF.', '<b>Opção 8</b>: andamento dos pedidos e declaração de quitação em PDF.',
     'O cliente precisa informar o CPF e a data de nascimento do titular antes do atendimento automático.'])]),
 ('trava', 'A trava não sobe pelo QR Code', 'Use a instalação pelo computador', [
   passos([('Confira o aparelho', 'Restaurado de fábrica, sem conta Google e conectado no Wi-Fi.'),
     ('Opções do desenvolvedor', 'Configurações → Sobre o telefone → toque 7 vezes em Número da versão. Ligue a Depuração USB.'),
     ('Baixe o instalador', 'Na etapa da trava, toque em Instalar pelo computador e baixe o instalador.'),
     ('Ligue o cabo e permita', 'Cabo USB de dados. No celular, marque Sempre permitir deste computador.'),
     ('Espere o PRONTO', 'Não tire o cabo antes de a janela mostrar PRONTO, contrato ligado.')]),
   '<div class="figs">' + fig('trava-2.jpg', 'Se o QR não funcionar') + fig('trava-3.jpg', 'Instalar pelo computador') + '</div>']),
 ('confirmou', 'A trava não confirmou', 'A caixa da venda não fica verde', [
   lista('info', ['Conecte o aparelho na internet e abra o app NexumCell uma vez.', 'Espere até 2 minutos com a tela da venda aberta.',
     'Continuou sem confirmar: abra o chat do portal com o protocolo da venda e o código do erro (1012).']),
   aviso('ruim', 'Não entregue', 'Sem a trava confirmada o aparelho não pode sair da loja.')]),
 ('analise', 'Proposta parada em análise', 'O resultado demora mais que o normal', [
   lista('info', ['Fique na tela da venda: o resultado aparece sozinho.', 'Casos com alerta vão para a análise manual da NexumCell, que pode levar mais tempo.',
     'Passou de 30 minutos: chame o chat do portal com o protocolo da venda.'])]),
 ('notebook', 'Notebook bloqueado ou não cadastrado', 'Nova venda bloqueada neste notebook', [
   passos([('Abra Meu notebook', 'Se o item não aparece no menu, o notebook já está cadastrado.'),
     ('Cadastre dentro da loja', 'Com a localização ligada. O suporte aprova.'),
     ('Informou que não está na loja por engano?', 'Fale com o suporte pelo chat para liberar de novo.')])]),
 ('qr', 'QR do notebook ou rosto não confere', 'Confirmação do vendedor no celular', [
   lista('info', ['Leia o QR com o seu próprio celular, logado com o seu ID.', 'Lugar claro, sem boné e sem óculos escuros.',
     'QR vencido: no notebook, toque em Gerar outro QR.'])]),
 ('acesso', 'Senha, acesso ou loja desativada', 'Telas de bloqueio do portal', [
   lista('info', ['"Seu acesso foi desativado": fale com o gerente da loja ou com o suporte.', '"Esta loja foi desativada": o gerente fala com o suporte pelo chat da própria tela de bloqueio.',
     'Esqueceu a senha: peça ao gerente ou ao suporte para gerar uma senha nova.'])]),
 ('cancelar', 'Venda com problema: cancelar', 'Quando a loja não consegue concluir ou corrigir', [
   passos([('Anote o protocolo', 'Na ficha da venda (ex.: V261129-123).'), ('Peça ao suporte', 'Pelo chat do portal, com o protocolo e o motivo.'),
     ('O suporte cancela', 'O aparelho volta ao estoque e a trava é retirada. Se a venda já tinha sido repassada, é gerado o estorno.')])]),
 ('roubo', 'Celular roubado, furtado ou perdido', 'O aparelho é travado para ninguém usar', [
   passos([('WhatsApp da central, opção 7', 'O cliente informa o que aconteceu e onde, e confirma com CONFIRMO.'),
     ('Boletim de ocorrência', 'Registrar e enviar o número pelo WhatsApp.'), ('Bloqueio do chip', 'Pedir à operadora.')]),
   aviso('atn', 'Importante', 'As parcelas continuam valendo, conforme o contrato.')]),
 ('vencimento', 'Mudar o vencimento ou renegociar', 'Pedidos do cliente', [
   lista('info', ['Mudar o dia do vencimento: WhatsApp opção 6, uma vez por contrato, dia de 1 a 28.', 'Renegociar o atraso: WhatsApp opção 4, parcelando em até 4 vezes.',
     'Quitar com desconto dos juros: WhatsApp opção 4 mostra o valor de hoje.'])]),
 ('codigos', 'Apareceu um código de erro', 'Cada código tem uma solução', [
   f'<p>Veja a lista completa em <a href="codigos.html">Códigos de erro</a>. Informe sempre o código no chat do portal.</p>']),
]

def gerar_rr():
    idx = '<div class="cartao"><div class="indice">' + ''.join(f'<a href="#{i}"><span class="n">{n}</span><span><b>{t}</b><small>{s}</small></span></a>' for n, (i, t, s, _) in enumerate(RR, 1)) + '</div></div>'
    secs = ''.join(f'<section class="cartao assunto" id="{i}" data-busca><div class="cab"><small>Resolve Rápido</small><a href="#topo">Menu</a></div><h2>{t}</h2><p style="margin-top:-6px;color:var(--sub)">{s}</p>{"".join(c)}</section>' for i, t, s, c in RR)
    return pagina('resolve-rapido.html', 'Resolve Rápido', 'Resolve Rápido', 'O problema e a solução, em poucos passos',
                  'Os problemas mais comuns do dia a dia da loja, do cliente e do sistema, com o caminho mais rápido para resolver.', idx + secs, 'Buscar problema (ex.: pagou e não liberou)')

# =========================================================== FAQ
FAQ = [
 ('bloqueio', 'Bloqueio e desbloqueio', [
   ('Por que o aparelho foi bloqueado?', 'Por parcela em atraso além da tolerância, por muitos dias sem internet ou por comunicação de roubo. O cliente é avisado antes pelo aparelho e pelo WhatsApp.'),
   ('Bloqueado, o aparelho faz chamadas?', 'Faz chamadas de emergência e permite falar com a NexumCell e com a loja.'),
   ('Como o cliente desbloqueia?', 'Pagando a parcela pelo PIX oficial. A liberação é automática em até 1 minuto, com internet.'),
   ('Dá para liberar só para pagar?', 'Sim. Pelo WhatsApp da central, opção 5: 20 minutos, até 2 vezes por parcela.'),
   ('A NexumCell vê as fotos e mensagens do cliente?', 'Não. O aplicativo não acessa fotos, mensagens, contatos ou contas. A localização é usada só para recuperar o aparelho, nos casos do contrato.')]),
 ('parcelas', 'Parcelas e pagamento', [
   ('Onde o cliente paga?', f'No app NexumCell ({URL["cliente"]}), em Parcelas → Pagar com PIX, ou pelo WhatsApp da central {CENTRAL}, que manda o QR Code e o código PIX.'),
   ('Pagando antes tem desconto?', 'Sim. Pagando até o vencimento, a parcela tem o desconto previsto no contrato. Quitar o contrato antecipado também reduz os juros.'),
   ('Dá para mudar o dia do vencimento?', 'Uma vez por contrato, escolhendo um dia de 1 a 28, pelo WhatsApp (opção 6) ou pelo app.'),
   ('Pode pagar em dinheiro na loja?', 'Não. Só pelos canais oficiais. Pagamento a terceiros não quita a parcela.'),
   ('O boleto sai no nome de quem?', 'Do titular do contrato, com o CPF do pagador.')]),
 ('contrato', 'Contrato e documentos', [
   ('Quais documentos são aceitos?', 'RG, nova carteira de identidade, CNH ou RNE, sempre o original e com foto.'),
   ('Como o cliente pega a segunda via do contrato?', 'No app, em Meu aparelho → Contrato assinado, ou pelo WhatsApp da central, opção 2, que manda o PDF.'),
   ('O cliente pode assinar no próprio celular?', 'Sim, pelo link de assinatura, que vale 24 horas.'),
   ('O que é o protocolo da venda?', 'Um código único (ex.: V261129-123) que identifica a venda. Com ele o suporte encontra tudo o que foi feito.')]),
 ('cancelamento', 'Cancelamento e troca', [
   ('O cliente se arrependeu. Dá para cancelar?', 'Na venda na loja, não por arrependimento depois de receber o aparelho. Na venda a distância, sim, em até 7 dias do recebimento.'),
   ('O aparelho veio com defeito.', 'Até 7 dias: troca pela loja, com caixa e acessórios. Depois: garantia legal de 90 dias pela assistência técnica.'),
   ('A venda deu problema e não concluiu.', 'O suporte cancela pelo protocolo da venda. O aparelho volta ao estoque.'),
   ('Venda cancelada depois do repasse.', 'Gera estorno: a loja devolve o valor ou ele é descontado do próximo repasse.')]),
 ('aparelho', 'O aparelho e a trava', [
   ('Como instalar a trava?', 'Restaurando de fábrica e lendo o QR Code na tela de boas-vindas (6 toques). Se não funcionar, pelo computador com cabo USB.'),
   ('Quando o aparelho pode ser entregue?', 'Só com a trava confirmada (caixa verde) e a entrada recebida.'),
   ('Um IMEI pode ser vendido de novo?', 'Só se não tiver contrato ativo. O sistema avisa "Este celular tem um contrato ativo".'),
   ('E se o celular for roubado?', 'O cliente comunica pelo WhatsApp (opção 7) e o aparelho é travado. As parcelas continuam valendo.')]),
 ('credito', 'Crédito e análise', [
   ('Qual é o limite aprovado?', 'Quando o sistema aprova, o limite pré-aprovado fica entre R$ 1.700 e R$ 4.000.'),
   ('O que é contraproposta?', 'Aprovação com entrada maior ou valor financiado menor. O vendedor oferece as condições ao cliente.'),
   ('Pode ter dois aparelhos no mesmo CPF?', 'Não, enquanto houver um em aberto. A NexumCell pode liberar o segundo para bom pagador.')]),
 ('atendimento', 'Atendimento', [
   ('Qual é o WhatsApp da central?', f'<a href="{WA}">{CENTRAL}</a>. O atendimento automático pede o CPF e a data de nascimento do titular.'),
   ('Onde a loja tira dúvidas do sistema?', 'No chat do portal (botão azul no canto da tela) e aqui na Central de guias.'),
   ('O que informar ao suporte?', 'O protocolo da venda ou do atendimento e o código do erro que apareceu na tela.')]),
]

def gerar_faq():
    idx = '<div class="cartao"><div class="indice">' + ''.join(f'<a href="#{i}"><span class="n">{n}</span><span><b>{t}</b><small>{len(q)} perguntas</small></span></a>' for n, (i, t, q) in enumerate(FAQ, 1)) + '</div></div>'
    secs = ''.join(f'<section class="cartao assunto faq" id="{i}" data-grupo><div class="cab"><small>Perguntas frequentes</small><a href="#topo">Menu</a></div><h2>{t}</h2>' +
                   ''.join(f'<details data-busca><summary>{p}</summary><div class="r">{r}</div></details>' for p, r in q) + '</section>' for i, t, q in FAQ)
    return pagina('faq.html', 'Perguntas frequentes', 'Perguntas frequentes', 'Respostas curtas para as dúvidas mais comuns',
                  'Bloqueio, parcelas, contrato, cancelamento, trava, crédito e atendimento.', idx + secs, 'Buscar pergunta (ex.: vencimento, roubo)')

# =========================================================== CÓDIGOS
GRUPOS = {'acesso': 'Acesso', 'venda': 'Venda', 'credito': 'Crédito', 'pagamento': 'Pagamento e bloqueio', 'loja': 'Loja', 'trava': 'Trava', 'sistema': 'Sistema'}
def gerar_cod():
    E = json.load(open(os.path.join(os.path.dirname(__file__), 'erros.json')))
    corpo = ''
    for g, nome in GRUPOS.items():
        l = [e for e in E if e.get('g') == g]
        if not l: continue
        corpo += f'<section class="cartao assunto" id="{g}" data-grupo><div class="cab"><small>Códigos de erro</small><a href="#topo">Menu</a></div><h2>{nome}</h2>'
        for e in l:
            vv = ''.join(f'<li>{html.escape(x)}</li>' for x in (e.get('v') or []))
            corpo += f'<div id="e{e["c"]}" data-busca style="padding:12px 0;border-bottom:1px solid var(--linha)"><div class="tt"><span class="cod">{e["c"]}</span> <b>{html.escape(e["t"])}</b></div><p style="margin:6px 0">{html.escape(e.get("x",""))}</p>{f"<ul class=\"lista sim\">{vv}</ul>" if vv else ""}</div>'
        corpo += '</section>'
    idx = '<div class="cartao"><div class="indice">' + ''.join(f'<a href="#{g}"><span class="n">{n}</span><span><b>{nome}</b><small>{len([e for e in E if e.get("g")==g])} códigos</small></span></a>' for n, (g, nome) in enumerate([x for x in GRUPOS.items() if any(e.get("g")==x[0] for e in E)], 1)) + '</div></div>'
    return pagina('codigos.html', 'Códigos de erro', 'Códigos de erro', 'O que cada código significa e o que fazer',
                  'Quando o sistema mostrar um código, procure aqui. Informe sempre o código no chat do portal.', idx + corpo, 'Digite o código ou o problema (ex.: 1010)')

def gerar_index():
    cards = [('guia-do-vendedor.html', 'livro', 'Guia do Vendedor', 'Regras, passo a passo da venda, contrato, trava, pagamento e onde pedir ajuda.', f'{len(GV)} assuntos'),
             ('resolve-rapido.html', 'raio', 'Resolve Rápido', 'O problema e a solução em poucos passos: pagou e não liberou, trava, acesso, cancelamento.', f'{len(RR)} soluções'),
             ('faq.html', 'duvida', 'Perguntas frequentes', 'Respostas curtas sobre bloqueio, parcelas, contrato, troca e atendimento.', f'{sum(len(q) for _,_,q in FAQ)} perguntas'),
             ('codigos.html', 'codigo', 'Códigos de erro', 'O que cada código da tela significa e o que fazer.', 'por assunto')]
    hub = '<div id="res" class="res cartao"></div><div id="conteudo"><div class="hub">' + ''.join(
        f'<a href="{u}"><div class="ic">{svg(i, 24)}</div><h2>{t}</h2><p>{d}</p><span class="ver">Abrir · {n}</span></a>' for u, i, t, d, n in cards) + '</div>'
    hub += ('<div class="cartao" style="margin-top:18px"><h2 style="margin:0 0 8px;font-size:18px;color:var(--navy)">Canais de atendimento</h2><div class="canais">'
            f'<div class="canal"><b>Chat do portal</b><small>Botão azul no canto da tela do portal do vendedor e do gerente.</small></div>'
            f'<div class="canal"><b>WhatsApp da central</b><small><a href="{WA}" target="_blank" rel="noopener">{CENTRAL}</a></small></div>'
            f'<div class="canal"><b>Portal do vendedor</b><small><a href="{URL["vendedor"]}">{URL["vendedor"]}</a></small></div>'
            f'<div class="canal"><b>App do cliente</b><small><a href="{URL["cliente"]}">{URL["cliente"]}</a></small></div></div></div></div>')
    return pagina('index.html', 'Central de guias', 'Central de guias NexumCell', 'Como podemos ajudar?',
                  'Guias para vender certo e resolver rápido. Busque por uma palavra ou escolha um guia.', hub, 'Buscar em todos os guias (ex.: trava, pix, contrato, 1010)', True)

if __name__ == '__main__':
    d = os.path.dirname(os.path.abspath(__file__))
    for nome, fn in [('index.html', gerar_index), ('guia-do-vendedor.html', gerar_gv), ('resolve-rapido.html', gerar_rr), ('faq.html', gerar_faq), ('codigos.html', gerar_cod)]:
        open(os.path.join(d, nome), 'w').write(fn()); print('ok', nome)
