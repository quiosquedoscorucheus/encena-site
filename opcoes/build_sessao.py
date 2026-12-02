"""Gera sessao.html (PT) e sessao-en.html (EN): pedido de sessão fotográfica. Usa o cabeçalho, estilos e rodapé de enviar.html."""
from pathlib import Path
R = Path(__file__).resolve().parent.parent
L = (R / "enviar.html").read_text().splitlines(keepends=True)
i_head = next(i for i, l in enumerate(L) if '<section class="page-head">' in l)
i_foot = next(i for i, l in enumerate(L) if '<footer class="site-footer">' in l)
i_foot_end = next(i for i, l in enumerate(L) if '</footer>' in l)
topo, rodape = "".join(L[:i_head]), "".join(L[i_foot:i_foot_end + 1])
CONC = ["Lisboa", "Alcochete", "Almada", "Amadora", "Barreiro", "Cascais", "Loures", "Mafra", "Moita", "Montijo",
        "Odivelas", "Oeiras", "Palmela", "Seixal", "Sesimbra", "Setúbal", "Sintra", "Vila Franca de Xira"]
opts = '<option value="Lisboa">Lisboa</option><option value="outro">Outro concelho ou cidade</option>'
corpo = f'''<section class="page-head">
  <div class="wrap">
    <h1 class="h1">Fotografamos a casa.</h1>
    <p class="lead">Vamos à casa, tiramos as fotos e entregamos tudo editado, com o virtual staging das divisões vazias. No concelho de Lisboa. Noutras cidades, deixa-nos o pedido e falamos contigo.</p>
    <p class="pill-inline">149 € por casa · Concelho de Lisboa · Sem IVA</p>
  </div>
</section>

<main class="page"><div class="wrap">
  <form id="f" novalidate>
    <fieldset>
      <legend>1. A casa</legend>
      <div class="row">
        <label>Concelho<select id="concelho" required><option value="">Escolhe…</option>{opts}</select></label>
        <label><span>Número de divisões <span class="opt">(aproximado)</span></span><input id="divisoes" type="number" min="1" max="30" inputmode="numeric"></label>
      </div>
      <label id="cidade-l" hidden>Qual?<input id="cidade" placeholder="Ex.: Oeiras, Porto"></label>
      <label><span>Morada ou zona <span class="opt">(opcional)</span></span><input id="morada" autocomplete="street-address"></label>
      <label><span>Quando é que a casa está disponível? <span class="opt">(opcional)</span></span><textarea id="disponibilidade" placeholder="Ex.: dias úteis de manhã; a chave está na agência"></textarea></label>
      <label><span>Notas <span class="opt">(opcional)</span></span><textarea id="notas" placeholder="Ex.: a casa está vazia; queremos as fotos até sexta"></textarea></label>
    </fieldset>
    <fieldset>
      <legend>2. Os teus dados</legend>
      <div class="row">
        <label>Nome<input id="nome" autocomplete="name" required></label>
        <label>Email<input id="email" type="email" autocomplete="email" inputmode="email" required></label>
      </div>
      <div class="row">
        <label><span>Telemóvel <span class="opt">(opcional)</span></span><input id="telefone" type="tel" autocomplete="tel"></label>
        <label><span>Agência <span class="opt">(opcional)</span></span><input id="agencia" autocomplete="organization"></label>
      </div>
      <label><span>Quem te recomendou? <span class="opt">(opcional)</span></span><input id="recomendado_por"></label>
    </fieldset>
    <div class="submit">
      <div id="erro" class="err" role="alert" hidden></div>
      <button class="btn btn-lg btn-arrow" id="enviar" type="submit">Pedir a sessão</button>
      <p class="note">Inclui até 15 fotos editadas e o virtual staging de até 3 divisões vazias. Fotos extra a 2,50 € e divisões extra a 5 € cada. Cancelar ou mudar a sessão depois das 18 h da véspera custa 25 €. Respondemos para marcar o dia.</p>
      <p class="note">Recomenda-nos a um colega: quando ele fizer o primeiro pedido, ganhas 10 € de crédito.</p>
    </div>
  </form>
  <section id="resultado" aria-live="polite" hidden>
    <h2 class="h2">Recebido.</h2>
    <p class="lead">Obrigado. Vamos responder-te para combinar a sessão.</p>
  </section>
</div></main>

'''
script = '''
<script>
(() => {
  const $ = (id) => document.getElementById(id);
  const API = "https://xquqgdrpincqehafuekz.supabase.co/functions/v1";
  const EN = document.documentElement.lang === "en";
  $("concelho").addEventListener("change", () => { $("cidade-l").hidden = $("concelho").value !== "outro"; });
  $("f").addEventListener("submit", async (e) => {
    e.preventDefault();
    const v = (id) => $(id).value.trim();
    const err = (m) => { $("erro").textContent = m; $("erro").hidden = !m; };
    if (!v("nome") || !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v("email"))) return err("Indica o teu nome e um email válido.");
    if (!v("concelho")) return err("Escolhe o concelho da casa.");
    if (v("concelho") === "outro" && !v("cidade")) return err("Diz-nos em que concelho ou cidade fica a casa.");
    err(""); $("enviar").disabled = true;
    try {
      const r = await fetch(`${API}/encena-sessao`, { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ nome: v("nome"), email: v("email"), telefone: v("telefone"), agencia: v("agencia"), concelho: v("concelho"), cidade: v("cidade"),
          morada: v("morada"), divisoes: v("divisoes"), disponibilidade: v("disponibilidade"), notas: v("notas"), recomendado_por: v("recomendado_por") }) });
      const d = await r.json();
      if (!r.ok) throw new Error((EN ? d.erro_en : d.erro) || "erro");
      $("f").hidden = true; $("resultado").hidden = false; window.scrollTo({ top: 0, behavior: "smooth" });
    } catch (x) { err(x.message === "erro" ? "Não conseguimos enviar. Tenta outra vez." : x.message); $("enviar").disabled = false; }
  });
})();
</script>
</body>
</html>
'''
pt = topo.replace("<title>encena. · Enviar fotos</title>", "<title>encena. · Sessão fotográfica</title>") + corpo + rodape + script
pt = pt.replace('href="enviar-en.html" hreflang="en"', 'href="sessao-en.html" hreflang="en"')
(R / "sessao.html").write_text(pt); print("ok sessao.html")

T = [
('<html lang="pt-PT">', '<html lang="en">'),
('<title>encena. · Sessão fotográfica</title>', '<title>encena. · Photo shoot</title>'),
('href="pt.html" aria-label="encena. — página inicial"', 'href="./" aria-label="encena. — home"'),
('<a class="btn btn-sm btn-ghost" href="pt.html">Voltar ao início</a>', '<a class="btn btn-sm btn-ghost" href="./">Back to home</a>'),
('<h1 class="h1">Fotografamos a casa.</h1>', '<h1 class="h1">We photograph the home.</h1>'),
('Vamos à casa, tiramos as fotos e entregamos tudo editado, com o virtual staging das divisões vazias. No concelho de Lisboa. Noutras cidades, deixa-nos o pedido e falamos contigo.',
 'We come to the home, take the photos and deliver everything edited, with virtual staging of the empty rooms. In the city of Lisbon. Elsewhere, leave us a request and we will get in touch.'),
('149 € por casa · Concelho de Lisboa · Sem IVA', '€149 a home · City of Lisbon · Excl. VAT'),
('>Outro concelho ou cidade<', '>Another municipality or city<'),
('<label id="cidade-l" hidden>Qual?', '<label id="cidade-l" hidden>Which one?'),
('placeholder="Ex.: Oeiras, Porto"', 'placeholder="e.g. Oeiras, Porto"'),
('err("Diz-nos em que concelho ou cidade fica a casa.")', 'err("Tell us which municipality or city the home is in.")'),
('<legend>1. A casa</legend>', '<legend>1. The home</legend>'),
('<label>Concelho<select', '<label>Municipality<select'),
('<option value="">Escolhe…</option>', '<option value="">Choose…</option>'),
('<span>Número de divisões <span class="opt">(aproximado)</span></span>', '<span>Number of rooms <span class="opt">(roughly)</span></span>'),
('<span>Morada ou zona <span class="opt">(opcional)</span></span>', '<span>Address or area <span class="opt">(optional)</span></span>'),
('<span>Quando é que a casa está disponível? <span class="opt">(opcional)</span></span>', '<span>When is the home available? <span class="opt">(optional)</span></span>'),
('placeholder="Ex.: dias úteis de manhã; a chave está na agência"', 'placeholder="e.g. weekday mornings; the key is at the agency"'),
('<span>Notas <span class="opt">(opcional)</span></span>', '<span>Notes <span class="opt">(optional)</span></span>'),
('placeholder="Ex.: a casa está vazia; queremos as fotos até sexta"', 'placeholder="e.g. the home is empty; we need the photos by Friday"'),
('<legend>2. Os teus dados</legend>', '<legend>2. Your details</legend>'),
('<label>Nome<input', '<label>Name<input'),
('<span>Telemóvel <span class="opt">(opcional)</span></span>', '<span>Phone <span class="opt">(optional)</span></span>'),
('<span>Agência <span class="opt">(opcional)</span></span>', '<span>Agency <span class="opt">(optional)</span></span>'),
('>Pedir a sessão<', '>Book the shoot<'),
('Inclui até 15 fotos editadas e o virtual staging de até 3 divisões vazias. Fotos extra a 2,50 € e divisões extra a 5 € cada. Cancelar ou mudar a sessão depois das 18 h da véspera custa 25 €. Respondemos para marcar o dia.',
 'Includes up to 15 edited photos and virtual staging of up to 3 empty rooms. Extra photos €2.50 and extra rooms €5 each. Cancelling or moving the shoot after 6 pm the day before costs €25. We will reply to set the day.'),
('Recomenda-nos a um colega: quando ele fizer o primeiro pedido, ganhas 10 € de crédito.', 'Refer a colleague: when they place their first order, you get €10 credit.'),
('<span>Quem te recomendou? <span class="opt">(opcional)</span></span>', '<span>Who referred you? <span class="opt">(optional)</span></span>'),
('<h2 class="h2">Recebido.</h2>', '<h2 class="h2">Received.</h2>'),
('Obrigado. Vamos responder-te para combinar a sessão.', 'Thank you. We will get back to you to arrange the shoot.'),
('aria-label="Rodapé"', 'aria-label="Footer"'),
('href="pt.html#regras">Regras', 'href="./#regras">Rules'), ('href="pt.html#como">Como funciona', 'href="./#como">How it works'),
('href="pt.html#preco">Preço', 'href="./#preco">Pricing'), ('href="pt.html#perguntas">Perguntas', 'href="./#perguntas">FAQ'),
('href="sessao-en.html" hreflang="en">EN', 'href="sessao.html" hreflang="pt-PT">PT'),
('err("Indica o teu nome e um email válido.")', 'err("Please enter your name and a valid email.")'),
('err("Escolhe o concelho da casa.")', 'err("Please choose the municipality.")'),
('"Não conseguimos enviar. Tenta outra vez."', '"We could not send it. Please try again."'),
]
en = pt
for a, b in T:
    assert a in en, a
    en = en.replace(a, b)
(R / "sessao-en.html").write_text(en); print("ok sessao-en.html")
