#!/usr/bin/env python3
"""Deep-dive PDF for the 7 Dec 2026 Thomas Aquinas lesson. Run with the WeasyPrint environment:
  /workspace/franzen_pdf_env/bin/python print/render_aquinas_pdf.py"""
from pathlib import Path
import cairosvg
from weasyprint import HTML
from aeL_common import doc, fig, pair
ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "public" / "img"; FIG = ROOT / "print" / "aeL_figures"
OUT = ROOT / "public" / "downloads" / "Thomas_Aquinas_Faith_Reason_and_the_Summa_Faria_Lesson_2026-12-07.pdf"
SVGS = ["Aquinas_Anatomy_of_a_Summa_Article_Faria_2026-12-07.svg", "Three_Lives_One_Argument_Aquinas_Erasmus_Luther_Faria_2026-12-07.svg", "Aquinas_Life_Timeline_Faria_2026-12-07.svg"]
def prep():
    FIG.mkdir(parents=True, exist_ok=True)
    for n in SVGS:
        src = IMG / n if (IMG / n).exists() else ROOT / "print" / "aeL_svg" / n
        cairosvg.svg2png(url=str(src), write_to=str(FIG / n.replace(".svg", ".png")), output_width=2400)
P = lambda n: f"print/aeL_figures/{n.replace('.svg','.png')}"
I = lambda n: f"public/img/{n}"
BODY = f'''
<p class="kicker">faria.jbf.com · jbf@jbf.com · <a href="https://faria.jbf.com/topics/148-thomas-aquinas-faith-reason-and-the-summa/">https://faria.jbf.com/topics/148-thomas-aquinas-faith-reason-and-the-summa/</a></p>
<h1>Thomas Aquinas: Faith, Reason, and the Summa</h1>
<p class="lede">The greatest work of medieval theology starts every section by arguing against itself.</p>
<p>A deep dive for the lesson of 7 December 2026. The web page is the short version. This sheet takes Aquinas from the family castle to the day he stopped writing, then adds the checked quotations, the paintings, the figures, and the sources. It follows the line of <a href="https://faria.jbf.com/topics/125-why-questioning-authority-socrates-to-darwin/">Why? Questioning Authority from Socrates to Darwin</a>, where Aquinas is the first of three names after Socrates, and it picks up Aristotle from <a href="https://faria.jbf.com/topics/147-aristotle-and-plato-forms-polity-and-the-middle/">Aristotle and Plato: Forms, Polity, and the Middle</a>. Two more pages follow in the same thread: <a href="https://faria.jbf.com/topics/149-erasmus-praise-of-folly-and-the-humanist-middle-way/">Erasmus</a> and <a href="https://faria.jbf.com/topics/150-martin-luther-theses-worms-and-the-reformation/">Martin Luther</a>.</p>

<h2>The Short Version</h2>
<ul>
<li><b>Method.</b> Every article of the <em>Summa Theologiae</em> states the objections first, in their strongest form, and only then gives his own answer.</li>
<li><b>Bet.</b> Faith and reason are allies, not rivals. "Grace does not destroy nature but perfects it."</li>
<li><b>Source.</b> He took Aristotle's habit of starting from what the senses give and built an entire theology on top of it.</li>
<li><b>Life.</b> A noble younger son who chose a new order of begging preachers against his family's will, and spent his last decade on one unfinished book.</li>
<li><b>End.</b> On 6 December 1273 he stopped writing: "everything I have written seems to me like straw." He died the following March.</li>
</ul>

<h2>The Method: Let the Other Side Go First</h2>
<p>Open the <em>Summa Theologiae</em> at Part I, question 2, article 3, "Whether God exists?" The first words are not a proof. They are an objection:</p>
<blockquote><p>It seems that God does not exist; because if one of two contraries be infinite, the other would be altogether destroyed. But the word "God" means that He is infinite goodness. If, therefore, God existed, there would be no evil discoverable; but there is evil in the world. Therefore God does not exist.</p></blockquote>
<p>That is the problem of evil, and he states it before he says a word of his own. A second objection follows: everything in the world can seem to be explained by nature and by human will, so God looks unnecessary. Only then does a very short counter-quotation appear, "I am Who am," from Exodus 3:14, and after it his answer, which begins "The existence of God can be proved in five ways." Last come replies to each objection. To the first he gives Augustine: God would allow evil only because His goodness and power can bring good out of it.</p>
{fig(P("Aquinas_Anatomy_of_a_Summa_Article_Faria_2026-12-07.svg"), "The anatomy of one Summa article, Part I, question 2, article 3. Quotation from the English Dominican translation (1920); the two objections are summarized. Figure by Faria.", "wide")}
<p>The structure was not his invention. It grew out of the medieval university's disputed question: a master posed a question, students raised objections, the master answered. What Aquinas did was to write that live exchange into a book, so that a reader hears the objector first. He also wrote it for beginners. The prologue quotes Paul, "as to infants in Christ, I gave you milk to drink, not meat," and says that is the plan for this work. The <em>Summa</em> has three parts: the first on God and creation, the second (in two sub-parts) on how human beings move toward God, and the third on Christ and the sacraments. He did not finish the third. He stopped at question 90, in the treatise on penance, and later hands completed it with a supplement drawn from his earlier commentary on Peter Lombard's <em>Sentences</em>.</p>

<h2>The Life: A Younger Son Who Would Not Be an Abbot</h2>
{fig(P("Aquinas_Life_Timeline_Faria_2026-12-07.svg"), "The life of Aquinas on a linear scale. Dates before 1256 are approximate. Figure by Faria.", "wide")}
<p><b>Roccasecca and Monte Cassino.</b> He was most likely born in the family castle of Roccasecca, near Aquino, in the Kingdom of Sicily, about 1225. His father, Landulf, was a knight in the service of the emperor Frederick II. Thomas was the youngest of nine children, and the family meant him for the abbacy of Monte Cassino, the oldest Benedictine monastery, where his father's brother Sinibald was abbot. A younger son of southern Italian nobility could expect nothing better. At five he began his schooling at Monte Cassino. In 1239 war between the emperor and the pope spilled into the abbey, and his parents sent him to the university in Naples. There he first met Aristotle, as read through the commentaries of Averroes, and there he came under the influence of a Dominican preacher.</p>
<p><b>The Dominicans.</b> At about nineteen he resolved to join the Dominicans, an order of preachers who lived by begging, then barely a generation old. His family was furious. The Dominicans tried to move him to Rome and Paris, but on the road his brothers seized him and returned him to the family castles, where he was held for nearly a year. The tradition adds a famous scene: his brothers sent a woman to tempt him, he drove her off with a burning log, and angels girded him with a belt of chastity. That scene comes from the canonization records and the early lives, and it is told as tradition, not as a document from the year itself.</p>
<p><b>Albert and the dumb ox.</b> About 1245 he went to Paris, and in 1248 followed Albert the Great to Cologne. The early biographies say his fellow students took his silence for slowness and called him the "dumb ox," and that Albert answered that the ox would one day bellow so loud it would be heard throughout the world. The story comes from the early lives, not from a witness. He became a master of theology at Paris in 1256, taught in Italy, and in 1265 began the <em>Summa</em> while teaching at the Dominican house of Santa Sabina in Rome. A second term as master in Paris (1268 to 1272) pulled him into hard quarrels, with radical Aristotelians on one side and conservative Franciscans on the other.</p>
{pair((I("Crivelli_Saint_Thomas_Aquinas_1476_National_Gallery.jpg"), "Carlo Crivelli, <em>Saint Thomas Aquinas</em>, 1476, panel from an altarpiece, National Gallery, London. He holds a book and a model church. Public domain, via Wikimedia Commons."), (I("Gozzoli_Triumph_of_Saint_Thomas_Aquinas_Louvre_c1471.jpg"), "Benozzo Gozzoli, <em>The Triumph of Saint Thomas Aquinas</em>, about 1471 (the Louvre dates it 1450 to 1475). Christ is above; Aquinas sits between Aristotle and Plato, with the defeated Averroes under his feet. Painted for Pisa Cathedral. Public domain, via Wikimedia Commons."))}

<h2>The Aristotle Problem</h2>
<p>In Aquinas's century, Aristotle came back to Europe. His natural philosophy and metaphysics returned to the Latin universities, much of it through Arabic translations and the commentaries of Averroes, whom Aquinas calls simply "the Commentator." Aristotle himself he calls "the Philosopher." The reaction was sharp. In 1210 a church synod at Sens forbade the reading of Aristotle's natural philosophy in Paris, on pain of excommunication, though the ban had only local force and its effect is uncertain. Some feared that a philosopher who knew nothing of Christ would swallow theology.</p>
<p>Aquinas bet the other way. If truth is one, then no true philosophy can finally contradict true faith. Reason and revelation are partners with different jobs. This is the place of the sentence that opens the lesson. In the first question of the <em>Summa</em>, on whether sacred teaching may use argument, he writes, in reply to an objection:</p>
<blockquote><p>Since therefore grace does not destroy nature but perfects it, natural reason should minister to faith as the natural bent of the will ministers to charity.</p></blockquote>
<p>That is <em>Summa Theologiae</em> I, question 1, article 8, reply to objection 2. The sentence is often quoted alone, but its job is narrow: it says reason has a servant's role inside theology, and that neither is destroyed by the other.</p>
<p>The bet did not win at once. In 1277 the bishop of Paris, Étienne Tempier, condemned 219 propositions, twenty of them Thomistic, and Aquinas's reputation suffered for years. The tide turned slowly. He was canonized by John XXII at Avignon on 18 July 1323, and Pius V named him a Doctor of the Church on 15 April 1567. At the Council of Trent the <em>Summa</em> was set on the altar beside the Bible. In 1879 Leo XIII's encyclical <em>Aeterni Patris</em> urged Catholic schools to take up his thought. The Gozzoli painting above is the victory picture, painted two centuries after the fight.</p>
<p>The Aristotle he took is the one in the <a href="https://faria.jbf.com/topics/147-aristotle-and-plato-forms-polity-and-the-middle/">last lesson</a>: the form lives inside things, so you start by looking. Raphael's Aristotle holds his hand level with the earth. Aquinas builds on that gesture.</p>

<h2>The Five Ways</h2>
<p>Aquinas's "five ways" are in the same article as the objections. He does not call them proofs in the modern sense. His own words are that the existence of God "can be proved in five ways," and what follows is five arguments that each start from an observation and ask what it requires. Modern philosophers still argue about how well they work. The point for this lesson is where they begin.</p>
<table>
<tr><th>Way</th><th>Starts from</th><th>Argues that</th></tr>
<tr><td>1. Motion</td><td>Things in the world are in motion, and nothing moves itself.</td><td>The chain of movers cannot run on forever; there must be a first mover, put in motion by no other.</td></tr>
<tr><td>2. Efficient cause</td><td>Things have causes, and nothing causes itself.</td><td>There must be a first cause.</td></tr>
<tr><td>3. Possibility and necessity</td><td>Things come to be and pass away; each could have not existed.</td><td>Not everything can be merely possible; something exists of necessity.</td></tr>
<tr><td>4. Degrees</td><td>Things are more and less good, true, and noble.</td><td>A standard must exist that is the greatest in being, the source of the rest.</td></tr>
<tr><td>5. Governance</td><td>Even things without intelligence act toward an end, like an arrow to a mark.</td><td>Some intelligence directs them, as the archer the arrow.</td></tr>
</table>
<p>Each argument ends, in his words, with a form of "and this everyone understands to be God." He never claimed reason could reach the whole faith. The Trinity and the Incarnation, he held, are known only by revelation.</p>

<h2>A Law Anyone Can Reason Toward</h2>
<p>The same bet shapes his ethics. In the second part of the <em>Summa</em> he defines law as "an ordinance of reason for the common good, made by him who has care of the community, and promulgated" (I-II, question 90, article 4). The first principle of the natural law, he says, is that "good is to be done and pursued, and evil is to be avoided" (I-II, question 94, article 2). The idea is that people can reason toward basic moral truths without a special revelation.</p>
<p>Seven centuries later Martin Luther King, Jr. used the idea in his <em>Letter from Birmingham Jail</em> (1963), citing Aquinas for the claim that an unjust law is a human law not rooted in eternal law and natural law. King names Socrates in the same letter, as the <a href="https://faria.jbf.com/topics/146-socrates-courage-trial-and-death/">lesson on Socrates</a> notes.</p>

<h2>The Straw</h2>
<p>On 6 December 1273, the feast of St. Nicholas, Aquinas said Mass in the chapel of St. Nicholas in the Dominican house at Naples. Something happened that changed him. Afterward he would not write or dictate. He stopped in the middle of the third part of the <em>Summa</em>, in the treatise on penance. His friend and secretary, Reginald of Piperno, was alarmed and pressed him. Reginald's account of the answer is the line the lesson quotes: "I cannot, because all that I have written seems like straw to me." The details beyond that line, including any longer version in which he swears Reginald to secrecy, rest on later retellings and are not relied on here.</p>
<p>The chain of the story matters. The account reaches us through testimony at the canonization inquiry of 1319, which comes down from Reginald by way of others, and it is not a statement Aquinas wrote down himself. No one has recorded what he saw. It is not a retraction: the Church canonized him fifty years later and made him a Doctor of the Church.</p>
<p>In early 1274 Pope Gregory X summoned him to the Second Council of Lyon. On the way, he fell ill, and he died at the Cistercian abbey of Fossanova on 7 March 1274. He was about forty-nine. This lesson was written the day after the 753rd anniversary of the straw.</p>

<h2>The Thread to Erasmus and Luther</h2>
<p>The synthesis became a target. On 4 September 1517, about eight weeks before the Ninety-five Theses, Luther presided over a debate against scholastic theology. Among its theses, number 41 says "Virtually the entire Ethics of Aristotle is the worst enemy of grace," and number 50, "Briefly, the whole Aristotle is to theology as darkness is to light." That is where the argument goes in the next lesson. <a href="https://faria.jbf.com/topics/149-erasmus-praise-of-folly-and-the-humanist-middle-way/">Erasmus</a> wanted the Church to go back to its sources and laugh at its excesses. <a href="https://faria.jbf.com/topics/150-martin-luther-theses-worms-and-the-reformation/">Luther</a> walked away.</p>
{fig(P("Three_Lives_One_Argument_Aquinas_Erasmus_Luther_Faria_2026-12-07.svg"), "Three lives on one scale, 1200 to 1560. Aquinas lived two centuries before Erasmus and Luther; they overlapped each other. Figure by Faria.", "wide")}

<h2>Quotations and Claims Checked</h2>
<table>
<tr><th style="width:30%">Claim</th><th>What the sources show</th></tr>
<tr><td>"Grace does not destroy nature but perfects it."</td><td>Confirmed: <em>Summa Theologiae</em> I, q. 1, a. 8, reply to objection 2. The English is from the Dominican translation (1920); the Latin is "gratia non tollat naturam, sed perficiat." Its meaning is narrow: natural reason ministers to faith.</td></tr>
<tr><td>"It seems that God does not exist."</td><td>Confirmed: the opening of I, q. 2, a. 3. It is the objection, in the objector's voice, not his own conclusion.</td></tr>
<tr><td>The objections come first.</td><td>Confirmed as the standard pattern of the <em>Summa</em>: objections, <em>sed contra</em>, <em>respondeo</em>, replies.</td></tr>
<tr><td>The "dumb ox."</td><td>Told in the early biographies, with Albert's bellowing reply. Not from a witness. Treated here as tradition.</td></tr>
<tr><td>The temptress and the belt of chastity.</td><td>In the canonization records and early lives. A pious tradition about the year of his captivity, not a contemporary document.</td></tr>
<tr><td>"Everything I have written seems to me like straw."</td><td>Reported by Reginald of Piperno, his secretary, and passed down through the testimony at the canonization inquiry of 1319. The wording varies between versions. Confirmed as reported, not as a text Aquinas wrote.</td></tr>
<tr><td>The "five proofs."</td><td>He says God's existence "can be proved in five ways" (<em>probari potest</em>). Whether they are proofs in the modern sense is disputed by philosophers. The page says "five ways."</td></tr>
<tr><td>Aquinas ended the Summa because he lost faith in it.</td><td>Not supported. The Church has never read the remark as a retraction; he was canonized and later named a Doctor of the Church.</td></tr>
<tr><td>King cites Aquinas in the <em>Letter from Birmingham Jail</em>.</td><td>Confirmed: King cites him for the rule that an unjust law is not rooted in eternal law and natural law.</td></tr>
<tr><td>Luther on Aristotle, 4 September 1517.</td><td>Confirmed from the English text of the 97 theses: thesis 41 and thesis 50, as quoted above.</td></tr>
</table>
<h2>Six Questions</h2>
<ol>
<li>Aquinas gave the objections first. Take something you believe strongly. What is the best objection to it, stated so that its owner would say, "Yes, that is my view"?</li>
<li>He thought a search from the senses and a revelation from above could never finally disagree. Do you? If they did, which would you trust first?</li>
<li>A disaster-risk map is built from data and a neighborhood is lived in. If they disagreed, would you start with the map, as the Philosopher might, or with the street?</li>
<li>The article method makes a writer state the other side before answering it. What would the evening news look like if it followed that rule?</li>
<li>Aquinas stopped writing because something he had seen outweighed all he had said. Have you ever known more than you could say?</li>
<li>Some of his teaching was condemned within three years of his death. He was canonized fifty years after. What does that say about judging a thinker in his own lifetime?</li>
</ol>

<div class="sources">
<h2>Sources</h2>
<p>Thomas Aquinas, <em>Summa Theologiae</em>, trans. Fathers of the English Dominican Province (1920), at <a href="https://www.newadvent.org/summa/">newadvent.org/summa</a>: I, q. 1, a. 8, ad 2; I, q. 2, a. 3; I-II, q. 90, a. 4; I-II, q. 94, a. 2.</p>
<p>Thomas Aquinas, <a href="https://en.wikipedia.org/wiki/Thomas_Aquinas">biographical outline</a> and <a href="https://en.wikipedia.org/wiki/Summa_Theologiae">the Summa's structure</a>, English Wikipedia, checked 7 December 2026, for the life dates, the Dominican captivity, Albert the Great, the second Paris regency, Fossanova, canonization (18 July 1323, John XXII), Doctor of the Church (15 April 1567, Pius V), the 1277 condemnation, and the Summa's parts.</p>
<p>English Wikipedia on Aquinas, the <em>Summa</em>, and the Condemnations of 1210 to 1277, for the 1210 synod of Sens and the 1277 condemnation.</p>
<p>Louvre, collections catalogue, <em>Le Triomphe de saint Thomas d'Aquin</em>, Benozzo Gozzoli, inv. 104: description of the composition and provenance (Pisa Cathedral).</p>
<p>Luther, <em>Disputation Against Scholastic Theology</em> (4 September 1517), theses 41 and 50, English text from <em>Luther's Works</em> vol. 31, as printed at scholasticus.wordpress.com.</p>
<p>Martin Luther King, Jr., <em>Letter from Birmingham Jail</em> (16 April 1963). The earlier pages in this thread: <a href="https://faria.jbf.com/topics/125-why-questioning-authority-socrates-to-darwin/">Why?: Questioning Authority from Socrates to Darwin</a>, <a href="https://faria.jbf.com/topics/146-socrates-courage-trial-and-death/">Socrates: Courage, the Trial, and the Cup</a>, and <a href="https://faria.jbf.com/topics/147-aristotle-and-plato-forms-polity-and-the-middle/">Aristotle and Plato: Forms, Polity, and the Middle</a>.</p>
<p>Images: Carlo Crivelli, <em>Saint Thomas Aquinas</em> (1476), National Gallery, London, public domain, Wikimedia Commons file "Saint Thomas Aquinas by Carlo Crivelli.jpg." Benozzo Gozzoli, <em>The Triumph of Saint Thomas Aquinas</em>, Louvre, public domain, Wikimedia Commons (photograph by Shonagon, 2024, of a public-domain painting).</p>
</div>
'''
def main():
    prep()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=doc("Thomas Aquinas: Faith, Reason, and the Summa", BODY), base_url=str(ROOT)).write_pdf(str(OUT))
    print(OUT, OUT.stat().st_size)
if __name__ == "__main__":
    main()
