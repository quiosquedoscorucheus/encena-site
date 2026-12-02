"""Gera fotografos.html (PT) e fotografos-en.html (EN): inscrição de fotógrafos na rede. Usa o cabeçalho, estilos e rodapé de enviar.html."""
from pathlib import Path
import html

R = Path(__file__).resolve().parent.parent
L = (R / "enviar.html").read_text().splitlines(keepends=True)
i_head = next(i for i, l in enumerate(L) if '<section class="page-head">' in l)
i_foot = next(i for i, l in enumerate(L) if '<footer class="site-footer">' in l)
i_foot_end = next(i for i, l in enumerate(L) if '</footer>' in l)
topo, rodape = "".join(L[:i_head]), "".join(L[i_foot:i_foot_end + 1])

CSS = """<style>
.passos{margin:0;padding-left:1.2em;display:grid;gap:var(--s2);font-size:16px;line-height:1.55}
.grupo{display:grid;gap:var(--s2)}
.grupo .lbl{font-weight:500;font-size:14px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips label{display:inline-flex;align-items:center;gap:8px;font-weight:400;font-size:15px;border:1px solid rgba(128,128,128,.45);border-radius:999px;padding:10px 14px;cursor:pointer;background:var(--white);color:var(--ink)}
.chips label:has(input:checked){border-color:currentColor;box-shadow:inset 0 0 0 1px currentColor}
.chips input,.aceito input{width:18px;height:18px;min-height:0;padding:0;margin:0;flex:none;accent-color:currentColor}
.aceito{display:flex;gap:12px;align-items:flex-start;font-weight:400;font-size:15px;line-height:1.55}
.cond{margin:0;padding-left:1.2em;display:grid;gap:4px;font-size:15px;line-height:1.5}
</style>
"""

PT = dict(
    lang='<html lang="pt-PT">', title="encena. · Fotografa connosco",
    h1="Fotografa connosco.",
    lead="Procuramos fotógrafos de interiores em todo o país. Tu fotografas a casa e envias-nos as fotos. A edição e o virtual staging ficam connosco.",
    pill="60 € por casa · Fora de Lisboa, dias com pelo menos 4 casas · Pagamento mensal",
    como="Como funciona",
    passos=["Inscreves-te. Vemos o teu portefólio e respondemos por email.",
            "Fazes uma sessão de teste, paga, para vermos o teu trabalho numa casa real.",
            "Se correr bem, entras na rede. Quando houver trabalho na tua zona, contactamos-te e escolhes se aceitas.",
            "Fora de Lisboa juntamos pelo menos 4 casas no mesmo dia e na mesma zona, para valer a pena a deslocação."],
    honesto="Não garantimos um número fixo de sessões. No início vai haver mais trabalho nalgumas zonas do que noutras.",
    l1="1. Sobre ti", nome="Nome", email="Email", tel="Telemóvel", opt="(opcional)",
    l2="2. Onde trabalhas", base="Concelho onde estás", base_ph="Ex.: Porto",
    zonas="Até onde te deslocas", zonas_ph="Ex.: Porto, Gaia, Matosinhos, Maia",
    dias_lbl="Dias em que costumas estar disponível",
    dias=[("seg", "Seg"), ("ter", "Ter"), ("qua", "Qua"), ("qui", "Qui"), ("sex", "Sex"), ("sáb", "Sáb"), ("dom", "Dom")],
    l3="3. O teu trabalho", port="Link para o teu portefólio", port_ph="Site, Instagram ou pasta partilhada com fotos de interiores",
    equip_lbl="Equipamento",
    equip=[("grande angular", "Grande angular"), ("tripé", "Tripé"), ("flash", "Flash"), ("drone", "Drone")],
    exp="Experiência em fotografia de imobiliário", exp_ph="Ex.: há 3 anos, sobretudo para agências da zona",
    notas="Notas", notas_ph="O que quiseres acrescentar",
    l4="4. Condições",
    cond=["60 € por casa, pagos uma vez por mês, contra a tua fatura.",
          "Envias as fotos originais (RAW ou JPEG em qualidade máxima) até 24 horas depois da sessão.",
          "A edição e o virtual staging são feitos pela nossa equipa, que entrega ao cliente.",
          "As imagens ficam cedidas à encena. e ao cliente para uso no anúncio e na divulgação do imóvel.",
          "Durante 12 meses não contactas diretamente os clientes que conheceste através de nós.",
          "Cancelamentos com menos de 24 horas de aviso são pagos."],
    aceito="Li e aceito estas condições.",
    nota_dados="Não pedimos NIF nem dados bancários nesta fase. Só se entrares na rede.",
    btn="Inscrever-me",
    ok_h="Recebido.", ok_p="Obrigado. Vamos ver o teu portefólio e respondemos por email.",
    e_nome="Indica o teu nome e um email válido.", e_base="Diz-nos onde estás baseado.",
    e_port="Indica um link para o teu portefólio.", e_aceito="Para te inscreveres tens de aceitar as condições.",
    e_gen="Não conseguimos enviar. Tenta outra vez.",
)
EN = dict(
    lang='<html lang="en">', title="encena. · Shoot with us",
    h1="Shoot with us.",
    lead="We are looking for interior photographers across Portugal. You photograph the home and send us the photos. Editing and virtual staging are on us.",
    pill="€60 a home · Outside Lisbon, days of at least 4 homes · Paid monthly",
    como="How it works",
    passos=["You sign up. We look at your portfolio and reply by email.",
            "You do a paid test shoot, so we can see your work in a real home.",
            "If it goes well, you join the network. When there is work in your area, we contact you and you decide whether to take it.",
            "Outside Lisbon we group at least 4 homes on the same day and in the same area, so the trip is worth it."],
    honesto="We do not promise a fixed number of shoots. Early on, some areas will have more work than others.",
    l1="1. About you", nome="Name", email="Email", tel="Phone", opt="(optional)",
    l2="2. Where you work", base="Municipality you are based in", base_ph="e.g. Porto",
    zonas="How far you travel", zonas_ph="e.g. Porto, Gaia, Matosinhos, Maia",
    dias_lbl="Days you are usually available",
    dias=[("seg", "Mon"), ("ter", "Tue"), ("qua", "Wed"), ("qui", "Thu"), ("sex", "Fri"), ("sáb", "Sat"), ("dom", "Sun")],
    l3="3. Your work", port="Link to your portfolio", port_ph="Website, Instagram or a shared folder with interior photos",
    equip_lbl="Equipment",
    equip=[("grande angular", "Wide-angle lens"), ("tripé", "Tripod"), ("flash", "Flash"), ("drone", "Drone")],
    exp="Real estate photography experience", exp_ph="e.g. 3 years, mostly for local agencies",
    notas="Notes", notas_ph="Anything you would like to add",
    l4="4. Terms",
    cond=["€60 a home, paid once a month against your invoice.",
          "You send the original photos (RAW or full-quality JPEG) within 24 hours of the shoot.",
          "Editing and virtual staging are done by our team, who deliver to the client.",
          "The images are licensed to encena. and the client for the listing and for promoting the property.",
          "For 12 months you do not contact clients you met through us directly.",
          "Cancellations with less than 24 hours' notice are paid."],
    aceito="I have read and accept these terms.",
    nota_dados="We do not ask for tax or bank details at this stage. Only if you join the network.",
    btn="Sign me up",
    ok_h="Received.", ok_p="Thank you. We will look at your portfolio and reply by email.",
    e_nome="Please enter your name and a valid email.", e_base="Tell us where you are based.",
    e_port="Please add a link to your portfolio.", e_aceito="You need to accept the terms to sign up.",
    e_gen="We could not send it. Please try again.",
)

def corpo(T):
    e = html.escape
    chips = lambda nome, ops: "".join(f'<label><input type="checkbox" name="{nome}" value="{e(v)}">{e(t)}</label>' for v, t in ops)
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    o = f'<span class="opt">{T["opt"]}</span>'
    return f'''<section class="page-head">
  <div class="wrap">
    <h1 class="h1">{T["h1"]}</h1>
    <p class="lead">{T["lead"]}</p>
    <p class="pill-inline">{e(T["pill"])}</p>
  </div>
</section>

<main class="page"><div class="wrap">
  <form id="f" novalidate>
    <fieldset>
      <legend>{T["como"]}</legend>
      <ol class="passos">{li(T["passos"])}</ol>
      <p class="note">{T["honesto"]}</p>
    </fieldset>
    <fieldset>
      <legend>{T["l1"]}</legend>
      <div class="row">
        <label>{T["nome"]}<input id="nome" autocomplete="name" required></label>
        <label>{T["email"]}<input id="email" type="email" autocomplete="email" inputmode="email" required></label>
      </div>
      <label><span>{T["tel"]} {o}</span><input id="telefone" type="tel" autocomplete="tel"></label>
    </fieldset>
    <fieldset>
      <legend>{T["l2"]}</legend>
      <div class="row">
        <label>{T["base"]}<input id="concelho" placeholder="{T["base_ph"]}" required></label>
        <label><span>{T["zonas"]} {o}</span><input id="zonas" placeholder="{T["zonas_ph"]}"></label>
      </div>
      <div class="grupo"><span class="lbl">{T["dias_lbl"]}</span><div class="chips">{chips("dias", T["dias"])}</div></div>
    </fieldset>
    <fieldset>
      <legend>{T["l3"]}</legend>
      <label>{T["port"]}<input id="portefolio" type="url" inputmode="url" placeholder="{T["port_ph"]}" required></label>
      <div class="grupo"><span class="lbl">{T["equip_lbl"]}</span><div class="chips">{chips("equipamento", T["equip"])}</div></div>
      <label><span>{T["exp"]} {o}</span><textarea id="experiencia" placeholder="{T["exp_ph"]}"></textarea></label>
      <label><span>{T["notas"]} {o}</span><textarea id="notas" placeholder="{T["notas_ph"]}"></textarea></label>
    </fieldset>
    <fieldset>
      <legend>{T["l4"]}</legend>
      <ul class="cond">{li(T["cond"])}</ul>
      <label class="aceito"><input type="checkbox" id="aceito">{T["aceito"]}</label>
      <p class="note">{T["nota_dados"]}</p>
    </fieldset>
    <div class="submit">
      <div id="erro" class="err" role="alert" hidden></div>
      <button class="btn btn-lg btn-arrow" id="enviar" type="submit">{T["btn"]}</button>
    </div>
  </form>
  <section id="resultado" aria-live="polite" hidden>
    <h2 class="h2">{T["ok_h"]}</h2>
    <p class="lead">{T["ok_p"]}</p>
  </section>
</div></main>

'''

def script(T):
    return '''
<script>
(() => {
  const $ = (id) => document.getElementById(id);
  const API = "https://xquqgdrpincqehafuekz.supabase.co/functions/v1";
  const M = %s;
  const marcados = (n) => [...document.querySelectorAll(`input[name="${n}"]:checked`)].map((x) => x.value);
  $("f").addEventListener("submit", async (e) => {
    e.preventDefault();
    const v = (id) => $(id).value.trim();
    const err = (m) => { $("erro").textContent = m; $("erro").hidden = !m; };
    if (!v("nome") || !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v("email"))) return err(M.e_nome);
    if (!v("concelho")) return err(M.e_base);
    if (!/\\S+\\.\\S+/.test(v("portefolio"))) return err(M.e_port);
    if (!$("aceito").checked) return err(M.e_aceito);
    err(""); $("enviar").disabled = true;
    try {
      const r = await fetch(`${API}/encena-fotografo`, { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ nome: v("nome"), email: v("email"), telefone: v("telefone"), concelho: v("concelho"), zonas: v("zonas"),
          portefolio: v("portefolio"), experiencia: v("experiencia"), notas: v("notas"),
          dias: marcados("dias"), equipamento: marcados("equipamento"), aceito: true }) });
      const d = await r.json();
      if (!r.ok) throw new Error((document.documentElement.lang === "en" ? d.erro_en : d.erro) || "erro");
      $("f").hidden = true; $("resultado").hidden = false; window.scrollTo({ top: 0, behavior: "smooth" });
    } catch (x) { err(x.message === "erro" || x.message === "Failed to fetch" ? M.e_gen : x.message); $("enviar").disabled = false; }
  });
})();
</script>
</body>
</html>
''' % __import__("json").dumps({k: T[k] for k in ("e_nome", "e_base", "e_port", "e_aceito", "e_gen")}, ensure_ascii=False)

base = topo.replace("<title>encena. · Enviar fotos</title>", "<title>{TITLE}</title>").replace("</head>", CSS + "</head>", 1)

# Rodapé: link para esta página em vez de "EN"/"PT" de enviar.
pt = base.replace("{TITLE}", PT["title"]).replace('href="enviar-en.html" hreflang="en"', 'href="fotografos-en.html" hreflang="en"') + corpo(PT) \
    + rodape.replace('href="enviar-en.html" hreflang="en"', 'href="fotografos-en.html" hreflang="en"') + script(PT)
(R / "fotografos.html").write_text(pt); print("ok fotografos.html")

T = [
    ('<html lang="pt-PT">', '<html lang="en">'),
    ('href="pt.html" aria-label="encena. — página inicial"', 'href="./" aria-label="encena. — home"'),
    ('<a class="btn btn-sm btn-ghost" href="pt.html">Voltar ao início</a>', '<a class="btn btn-sm btn-ghost" href="./">Back to home</a>'),
    ('href="fotografos-en.html" hreflang="en"', 'href="fotografos.html" hreflang="pt-PT"'),
]
en_topo = base.replace("{TITLE}", EN["title"])
en_rod = rodape.replace('href="enviar-en.html" hreflang="en">EN', 'href="fotografos.html" hreflang="pt-PT">PT')
for a, b in [('aria-label="Rodapé"', 'aria-label="Footer"'), ('href="pt.html#regras">Regras', 'href="./#regras">Rules'),
             ('href="pt.html#como">Como funciona', 'href="./#como">How it works'), ('href="pt.html#preco">Preço', 'href="./#preco">Pricing'),
             ('href="pt.html#perguntas">Perguntas', 'href="./#perguntas">FAQ')]:
    assert a in en_rod, a
    en_rod = en_rod.replace(a, b)
en = en_topo
for a, b in T[:3]:
    assert a in en, a
    en = en.replace(a, b)
en = en.replace('href="enviar-en.html" hreflang="en"', 'href="fotografos.html" hreflang="pt-PT"')
en = en + corpo(EN) + en_rod + script(EN)
(R / "fotografos-en.html").write_text(en); print("ok fotografos-en.html")
