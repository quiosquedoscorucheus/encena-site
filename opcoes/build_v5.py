"""Gera v5.html (PT) e v5-en.html (EN) a partir de v5.tpl.html."""
import json
from pathlib import Path

D = Path(__file__).parent
TPL = (D / "v5.tpl.html").read_text()


def faq(items):
    return "\n        ".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)


PT = dict(
    lang="pt-PT", title="Virtual Staging em Lisboa",
    meta="A mesma sala, mobilada e com luz. Virtual Staging revisto pela nossa equipa, com a etiqueta “Virtually staged”. Amostra grátis; só pagas quando aprovares.",
    nav_label="Principal", nav_rules="Regras", nav_how="Como funciona", nav_price="Preço", nav_faq="Perguntas", nav_photog="És fotógrafo?", photog_href="fotografos.html",
    other_href="v5-en.html", other_lang="en", other_label="EN", cta_short="Amostra grátis",
    hero_aria="O mesmo quarto em Alvalade, antes e em Warm Nordic",
    hero_sub="A mesma divisão, mobilada e com luz. Para a casa que estás a vender.",
    hero_btn="Ver a minha casa mobilada", hero_micro="Grátis. Uma foto. Sem cartão.",
    pills_label="Ver o quarto", before="Antes", after="Depois",
    hero_cap="Quarto em Alvalade · fotografado com o telemóvel",
    ba_title="Mesma divisão. Mesma janela.", ba_sub="As paredes, a planta e a luz ficam. Só muda o que se pode mudar.",
    ba_alt_after="O mesmo escritório depois: secretária arrumada, cadeira, tapete e plantas, com a janela e o chão originais",
    ba_alt_before="O escritório antes: sacos, roupa e cabos espalhados",
    ba_slider="Arrasta para comparar o antes e o depois",
    ba_cap="Escritório em Alvalade, Lisboa. Arrasta para comparar.",
    rules_eyebrow="O que nunca fazemos",
    rule1="Não mudamos a planta.", rule2="Não inventamos vistas.",
    rules_end_b="Se a janela mudou de sítio, a imagem não sai daqui.",
    rules_end="Cada foto é revista pela nossa equipa e leva a etiqueta “Virtually staged”.",
    how_title="Três passos. Do telemóvel ao anúncio.",
    s1_t="Envias uma foto.", s1_p="Tirada com o telemóvel, de uma divisão vazia ou cheia de coisas. Escolhes o estilo.",
    s2_t="Vês a amostra.", s2_p="Em minutos, essa divisão mobilada. Com marca de água e grátis.",
    s3_t="Aprovas. Só depois pagas.", s3_p="Vês a casa toda em minutos e pedes ajustes, que fazemos no mesmo dia. Quando aprovares, cobramos e entregamos a versão final, revista uma a uma, em 24 h.",
    who_title="Um estúdio pequeno. De propósito.",
    who_text="Somos de Lisboa. A nossa equipa revê cada imagem antes de a entregar. Quando tiveres uma dúvida, falas com quem tratou da tua casa.",
    price_eyebrow="Preço", per_photo="por foto", price_cap="Nunca mais de 39 € por casa.",
    cmp_label="Pacotes", cmp_1="1 casa", v_1="39 €", cmp_5="5 casas", v_5="169 € · 33,80 €/casa", cmp_10="10 casas", v_10="299 € · 29,90 €/casa",
    guarantee="Só pagas quando aprovares.",
    guarantee_sub="Se não ficar bem, não pagas nada.",
    shoot_eyebrow="Também fotografamos", shoot_title="Em Lisboa, vamos lá e fotografamos a casa.",
    shoot_text="A partir de 149 € por casa: até 15 fotos editadas e o virtual staging de até 3 divisões vazias, incluído. Fotos extra a 2,50 €. No concelho de Lisboa; noutras cidades, fala connosco. Sem IVA.",
    shoot_btn="Pedir uma sessão", shoot_href="sessao.html",
    biz_eyebrow="Agências, redes e promotores", biz_title="Muitas casas por mês? Fazemos-te uma proposta.", biz_text="Preços por volume, fatura mensal e um contacto direto na nossa equipa. Também para empreendimentos em obra.", biz_btn="Pedir proposta", biz_href="proposta.html",
    price_fine="Preço de lançamento até 31 de março de 2027. Sem IVA. Os pacotes valem 6 meses, e cada casa só gasta um crédito quando a aprovares. Recomenda-nos a um colega: no primeiro pedido dele, ganhas 10 € de crédito.",
    faq_title="Perguntas.",
    faq=faq([
        ("Posso pôr estas fotos no Idealista ou no Imovirtual?", "Sim. Todas levam a etiqueta “Virtually staged”, e nunca mudamos a planta nem inventamos vistas."),
        ("Como fazem as imagens?", "Usamos ferramentas de inteligência artificial para criar o mobiliário, e a nossa equipa revê cada imagem antes de a entregar."),
        ("E se a casa estiver cheia de coisas?", "É o caso mais comum. Tiramos a desarrumação e os objetos pessoais e mobilamos de novo."),
        ("Quanto tempo demora?", "A amostra chega em minutos. A casa toda também. Os ajustes ficam feitos no mesmo dia útil e a versão final chega em 24 h depois de aprovares."),
        ("E se não gostar?", "Diz-nos o quê. Cada foto inclui 3 ajustes de gosto: outro sofá, outra cor, outro estilo. Os nossos erros corrigimos sempre, sem limite. E só pagas quando aprovares."),
        ("Porque há marca de água antes de pagar?", "Para veres tudo antes de pagar, sem risco para nenhum dos lados. Depois de pagares, as fotos são tuas para os anúncios desse imóvel."),
        ("Sou particular, não consultor.", "Funciona igual: amostra grátis e o mesmo preço."),
        ("Com quem falo?", "Com a pessoa que tratou das tuas fotos. Sem tickets nem respostas automáticas."),
    ]),
    close_title="Vê a tua casa mobilada.", close_sub="Uma foto. Minutos. Grátis.", close_btn="Ver a amostra grátis",
    foot_label="Rodapé",
    lis_json=json.dumps({"city": "Lisboa", "open": "estúdio aberto", "closed": "respondemos às 9h"}, ensure_ascii=False),
)

EN = dict(
    lang="en", title="Virtual Staging from Lisbon",
    meta="The same room, furnished and full of light. Virtual Staging checked by our team and labelled “Virtually staged”. Free sample; you only pay once you approve.",
    nav_label="Main", nav_rules="Rules", nav_how="How it works", nav_price="Pricing", nav_faq="FAQ", nav_photog="Photographers", photog_href="fotografos-en.html",
    other_href="v5.html", other_lang="pt-PT", other_label="PT", cta_short="Free sample",
    hero_aria="The same bedroom in Lisbon, before and in Warm Nordic",
    hero_sub="The same room, furnished and full of light. For the home you're selling.",
    hero_btn="See my home furnished", hero_micro="Free. One photo. No card.",
    pills_label="View the bedroom", before="Before", after="After",
    hero_cap="Bedroom in Alvalade, Lisbon · shot on a phone",
    ba_title="Same room. Same window.", ba_sub="Walls, layout and light stay. Only what can change, changes.",
    ba_alt_after="The same study after: a tidy desk, chair, rug and plants, with the original window and floor",
    ba_alt_before="The study before: bags, clothes and cables everywhere",
    ba_slider="Drag to compare before and after",
    ba_cap="Study in Alvalade, Lisbon. Drag to compare.",
    rules_eyebrow="What we never do",
    rule1="We never change the floor plan.", rule2="We never fake the view.",
    rules_end_b="If a window moved, the image doesn't leave our studio.",
    rules_end="Our team checks every photo, and every photo carries the label “Virtually staged”.",
    how_title="Three steps. From your phone to your listing.",
    s1_t="Send one photo.", s1_p="Taken on your phone, of an empty or cluttered room. Pick a style.",
    s2_t="See the sample.", s2_p="In minutes, that room furnished. Watermarked and free.",
    s3_t="Approve. Then pay.", s3_p="See the whole home in minutes and ask for changes, which we make the same day. Once you approve, we charge and deliver the final set, checked one by one, within 24 h.",
    who_title="A small studio. On purpose.",
    who_text="We're based in Lisbon. Our team checks every image before delivery. Got a question? You talk to whoever worked on your home.",
    price_eyebrow="Pricing", per_photo="per photo", price_cap="Never more than €39 a home.",
    cmp_label="Packs", cmp_1="1 home", v_1="€39", cmp_5="5 homes", v_5="€169 · €33.80/home", cmp_10="10 homes", v_10="€299 · €29.90/home",
    guarantee="You only pay once you approve.",
    guarantee_sub="If it isn't right, you pay nothing.",
    shoot_eyebrow="We also shoot", shoot_title="In Lisbon, we come over and photograph the home.",
    shoot_text="From €149 a home: up to 15 edited photos and virtual staging of up to 3 empty rooms, included. Extra photos €2.50. In the city of Lisbon; elsewhere, get in touch. Excl. VAT.",
    shoot_btn="Book a shoot", shoot_href="sessao-en.html",
    biz_eyebrow="Agencies, networks and developers", biz_title="Lots of homes a month? We will make you a proposal.", biz_text="Volume pricing, monthly invoicing and a direct contact in our team. Also for developments under construction.", biz_btn="Request a proposal", biz_href="proposta-en.html",
    price_fine="Launch price until 31 March 2027. Excl. VAT. Packs last 6 months, and each home only uses a credit once you approve it. Refer a colleague: on their first order, you get €10 credit.",
    faq_title="Questions.",
    faq=faq([
        ("Can I use these photos in my listing?", "Yes. Every image carries the label “Virtually staged”, and we never change the floor plan or fake the view."),
        ("How are the images made?", "We use AI tools to create the furniture, and our team reviews every image before delivery."),
        ("What if the room is full of stuff?", "That's the most common case. We remove clutter and personal items, then furnish it again."),
        ("How long does it take?", "The sample arrives in minutes, and so does the whole home. Changes are done the same working day, and the final set arrives within 24 h of your approval."),
        ("What if I don't like it?", "Tell us what. Each photo includes 3 style changes: another sofa, colour or style. Our own mistakes are always fixed, no limit. And you only pay once you approve."),
        ("Why the watermark before payment?", "So you can see everything before you pay, with no risk on either side. Once paid, the photos are yours to use in that property's listings."),
        ("I'm a homeowner, not an agent.", "Same process: free sample, same price."),
        ("Who do I talk to?", "The person who worked on your photos. No tickets, no bots."),
    ]),
    close_title="See your home furnished.", close_sub="One photo. Minutes. Free.", close_btn="See the free sample",
    foot_label="Footer",
    lis_json=json.dumps({"city": "Lisbon", "open": "studio open", "closed": "back at 9am"}),
)

def render(d, enviar, outro):
    html = TPL
    for k, v in d.items():
        html = html.replace("{{" + k + "}}", v)
    assert "{{" not in html, [l for l in html.splitlines() if "{{" in l][:3]
    html = html.replace("../enviar.html", "../" + enviar)
    return html.replace('href="' + d["other_href"] + '"', 'href="' + outro + '"')


# Pré-visualizações em /opcoes
(D / "v5.html").write_text(render(PT, "enviar.html", "v5-en.html")); print("ok v5.html")
(D / "v5-en.html").write_text(render(EN, "enviar-en.html", "v5.html")); print("ok v5-en.html")

# Site principal: inglês na raiz (index.html), português em pt.html
def raiz(html):
    html = html.replace('href="../', 'href="').replace('src="../', 'src="').replace('"../img/', '"img/')
    html = html.replace('href="motion.css', 'href="opcoes/motion.css').replace('src="lenis.min.js', 'src="opcoes/lenis.min.js').replace('src="motion.js', 'src="opcoes/motion.js')
    html = html.replace('<meta name="robots" content="noindex">\n', "")
    html = html.replace('hreflang="pt-PT" href="v5.html"', 'hreflang="pt-PT" href="pt.html"').replace('hreflang="en" href="v5-en.html"', 'hreflang="en" href="./"')
    assert "../" not in html, [l for l in html.splitlines() if "../" in l][:3]
    return html

(D.parent / "index.html").write_text(raiz(render(EN, "enviar-en.html", "pt.html"))); print("ok index.html (EN)")
(D.parent / "pt.html").write_text(raiz(render(PT, "enviar.html", "./"))); print("ok pt.html (PT)")
