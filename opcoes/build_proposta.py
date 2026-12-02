"""Gera proposta.html (PT) e proposta-en.html (EN): pedido de proposta de agências, redes, promotores e investidores. Usa o cabeçalho, estilos e rodapé de enviar.html."""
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
    lang='<html lang="pt-PT">', title="encena. · Pedir proposta",
    h1="Pedir proposta.",
    lead="Para agências, redes, promotores e investidores. Diz-nos o que precisas e quantas casas tens por mês. Preparamos uma proposta à tua medida.",
    l1="1. Os teus dados", nome="Nome", email="Email", tel="Telemóvel", opt="(opcional)", emp="Empresa",
    l2="2. O que precisas", tipo="Somos", tipo_ph="Escolhe…",
    tipos=[("agência", "Uma agência imobiliária"), ("rede", "Uma rede ou franchising"), ("promotor", "Um promotor"), ("investidor", "Um investidor"), ("outro", "Outro")],
    vol="Casas por mês", vol_ph="Ex.: 10", zona="Zona", zona_ph="Ex.: Lisboa e Oeiras",
    msg="Mensagem", msg_ph="Ex.: fotos e staging para as casas vazias; um empreendimento de 20 frações em obra",
    nota="Respondemos por email com uma proposta.",
    btn="Pedir proposta", ok_h="Recebido.", ok_p="Obrigado. Vamos preparar a proposta e entramos em contacto contigo.",
    e_nome="Indica o teu nome e um email válido.", e_tipo="Diz-nos que tipo de empresa és.", e_gen="Não conseguimos enviar. Tenta outra vez.",
)
EN = dict(
    lang='<html lang="en">', title="encena. · Request a proposal",
    h1="Request a proposal.",
    lead="For agencies, networks, developers and investors. Tell us what you need and how many homes you have a month. We will put together a proposal for you.",
    l1="1. Your details", nome="Name", email="Email", tel="Phone", opt="(optional)", emp="Company",
    l2="2. What you need", tipo="We are", tipo_ph="Choose…",
    tipos=[("agência", "A real estate agency"), ("rede", "A network or franchise"), ("promotor", "A developer"), ("investidor", "An investor"), ("outro", "Other")],
    vol="Homes a month", vol_ph="e.g. 10", zona="Area", zona_ph="e.g. Lisbon and Oeiras",
    msg="Message", msg_ph="e.g. photos and staging for empty homes; a 20-unit development under construction",
    nota="We will reply by email with a proposal.",
    btn="Request a proposal", ok_h="Received.", ok_p="Thank you. We will prepare the proposal and get in touch.",
    e_nome="Please enter your name and a valid email.", e_tipo="Tell us what kind of company you are.", e_gen="We could not send it. Please try again.",
)

def corpo(T):
    e = html.escape
    o = f'<span class="opt">{T["opt"]}</span>'
    ops = "".join(f'<option value="{e(v)}">{e(t)}</option>' for v, t in T["tipos"])
    return f"""<section class="page-head">
  <div class="wrap">
    <h1 class="h1">{T["h1"]}</h1>
    <p class="lead">{T["lead"]}</p>
  </div>
</section>

<main class="page"><div class="wrap">
  <form id="f" novalidate>
    <fieldset>
      <legend>{T["l1"]}</legend>
      <div class="row">
        <label>{T["nome"]}<input id="nome" autocomplete="name" required></label>
        <label>{T["email"]}<input id="email" type="email" autocomplete="email" inputmode="email" required></label>
      </div>
      <div class="row">
        <label><span>{T["tel"]} {o}</span><input id="telefone" type="tel" autocomplete="tel"></label>
        <label><span>{T["emp"]} {o}</span><input id="empresa" autocomplete="organization"></label>
      </div>
    </fieldset>
    <fieldset>
      <legend>{T["l2"]}</legend>
      <div class="row">
        <label>{T["tipo"]}<select id="tipo" required><option value="">{T["tipo_ph"]}</option>{ops}</select></label>
        <label><span>{T["vol"]} {o}</span><input id="volume" inputmode="numeric" placeholder="{T["vol_ph"]}"></label>
      </div>
      <label><span>{T["zona"]} {o}</span><input id="zona" placeholder="{T["zona_ph"]}"></label>
      <label><span>{T["msg"]} {o}</span><textarea id="mensagem" placeholder="{T["msg_ph"]}"></textarea></label>
    </fieldset>
    <div class="submit">
      <div id="erro" class="err" role="alert" hidden></div>
      <button class="btn btn-lg btn-arrow" id="enviar" type="submit">{T["btn"]}</button>
      <p class="note">{T["nota"]}</p>
    </div>
  </form>
  <section id="resultado" aria-live="polite" hidden>
    <h2 class="h2">{T["ok_h"]}</h2>
    <p class="lead">{T["ok_p"]}</p>
  </section>
</div></main>

"""

def script(T):
    return """
<script>
(() => {
  const $ = (id) => document.getElementById(id);
  const API = "https://xquqgdrpincqehafuekz.supabase.co/functions/v1";
  const M = %s;
  $("f").addEventListener("submit", async (e) => {
    e.preventDefault();
    const v = (id) => $(id).value.trim();
    const err = (m) => { $("erro").textContent = m; $("erro").hidden = !m; };
    if (!v("nome") || !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v("email"))) return err(M.e_nome);
    if (!v("tipo")) return err(M.e_tipo);
    err(""); $("enviar").disabled = true;
    try {
      const r = await fetch(`${API}/encena-proposta`, { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ nome: v("nome"), email: v("email"), telefone: v("telefone"), empresa: v("empresa"), tipo: v("tipo"),
          volume: v("volume"), zona: v("zona"), mensagem: v("mensagem") }) });
      const d = await r.json();
      if (!r.ok) throw new Error((document.documentElement.lang === "en" ? d.erro_en : d.erro) || "erro");
      $("f").hidden = true; $("resultado").hidden = false; window.scrollTo({ top: 0, behavior: "smooth" });
    } catch (x) { err(x.message === "erro" || x.message === "Failed to fetch" ? M.e_gen : x.message); $("enviar").disabled = false; }
  });
})();
</script>
</body>
</html>
""" % __import__("json").dumps({k: T[k] for k in ("e_nome", "e_tipo", "e_gen")}, ensure_ascii=False)

base = topo.replace("<title>encena. · Enviar fotos</title>", "<title>{TITLE}</title>")

# Rodapé: link para esta página em vez de "EN"/"PT" de enviar.
pt = base.replace("{TITLE}", PT["title"]).replace('href="enviar-en.html" hreflang="en"', 'href="proposta-en.html" hreflang="en"') + corpo(PT) \
    + rodape.replace('href="enviar-en.html" hreflang="en"', 'href="proposta-en.html" hreflang="en"') + script(PT)
(R / "proposta.html").write_text(pt); print("ok proposta.html")

T = [
    ('<html lang="pt-PT">', '<html lang="en">'),
    ('href="pt.html" aria-label="encena. — página inicial"', 'href="./" aria-label="encena. — home"'),
    ('<a class="btn btn-sm btn-ghost" href="pt.html">Voltar ao início</a>', '<a class="btn btn-sm btn-ghost" href="./">Back to home</a>'),
    ('href="proposta-en.html" hreflang="en"', 'href="proposta.html" hreflang="pt-PT"'),
]
en_topo = base.replace("{TITLE}", EN["title"])
en_rod = rodape.replace('href="enviar-en.html" hreflang="en">EN', 'href="proposta.html" hreflang="pt-PT">PT')
for a, b in [('aria-label="Rodapé"', 'aria-label="Footer"'), ('href="pt.html#regras">Regras', 'href="./#regras">Rules'),
             ('href="pt.html#como">Como funciona', 'href="./#como">How it works'), ('href="pt.html#preco">Preço', 'href="./#preco">Pricing'),
             ('href="pt.html#perguntas">Perguntas', 'href="./#perguntas">FAQ')]:
    assert a in en_rod, a
    en_rod = en_rod.replace(a, b)
en = en_topo
for a, b in T[:3]:
    assert a in en, a
    en = en.replace(a, b)
en = en.replace('href="enviar-en.html" hreflang="en"', 'href="proposta.html" hreflang="pt-PT"')
en = en + corpo(EN) + en_rod + script(EN)
(R / "proposta-en.html").write_text(en); print("ok proposta-en.html")
