#!/usr/bin/env python3
"""Deep-dive PDF for the 7 Dec 2026 Erasmus lesson.
  /workspace/franzen_pdf_env/bin/python print/render_erasmus_pdf.py"""
from pathlib import Path
import cairosvg
from weasyprint import HTML
from aeL_common import doc, fig, pair
ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "public" / "img"; FIG = ROOT / "print" / "aeL_figures"
OUT = ROOT / "public" / "downloads" / "Erasmus_Praise_of_Folly_and_the_Humanist_Middle_Way_Faria_Lesson_2026-12-07.pdf"
SVGS = ["Erasmus_Life_Timeline_Faria_2026-12-07.svg", "Three_Lives_One_Argument_Aquinas_Erasmus_Luther_Faria_2026-12-07.svg"]
def prep():
    FIG.mkdir(parents=True, exist_ok=True)
    for n in SVGS:
        src = IMG / n if (IMG / n).exists() else ROOT / "print" / "aeL_svg" / n
        cairosvg.svg2png(url=str(src), write_to=str(FIG / n.replace(".svg", ".png")), output_width=2400)
P = lambda n: f"print/aeL_figures/{n.replace('.svg','.png')}"
I = lambda n: f"public/img/{n}"
BODY = f'''
<p class="kicker">faria.jbf.com · jbf@jbf.com · <a href="https://faria.jbf.com/topics/149-erasmus-praise-of-folly-and-the-humanist-middle-way/">https://faria.jbf.com/topics/149-erasmus-praise-of-folly-and-the-humanist-middle-way/</a></p>
<h1>Erasmus: The Praise of Folly and the Humanist Middle Way</h1>
<p class="lede">Erasmus named his most famous book after a pun on a friend's surname.</p>
<p>A deep dive for the lesson of 7 December 2026. The web page is the short version. This sheet follows Erasmus from an orphaned schoolboy in the Low Countries to the most famous scholar in Europe, then through the joke, the Greek text, and the argument with Luther that cost him half his friends. It takes up the second of three names from <a href="https://faria.jbf.com/topics/125-why-questioning-authority-socrates-to-darwin/">Why? Questioning Authority from Socrates to Darwin</a>, and follows <a href="https://faria.jbf.com/topics/148-thomas-aquinas-faith-reason-and-the-summa/">Thomas Aquinas</a>. The next lesson is <a href="https://faria.jbf.com/topics/150-martin-luther-theses-worms-and-the-reformation/">Martin Luther</a>.</p>

<h2>The Short Version</h2>
<ul>
<li><b>Joke.</b> <em>The Praise of Folly</em> (1511) is a speech by Folly in praise of herself. The Greek word for folly, <em>moria</em>, puns on the name of his host, Thomas More.</li>
<li><b>Sources.</b> His slogan, in effect, was <em>ad fontes</em>: go back to the sources. His 1516 Greek New Testament was the first to be published.</li>
<li><b>Break.</b> The saying that he laid the egg Luther hatched is not his own. On one question, free will, he and Luther stopped being allies in 1524 to 1525.</li>
<li><b>Middle.</b> He never left the Church and never joined the Reformation. Both camps pressed him to choose, and he would not.</li>
</ul>

<h2>A Boy at the Edge of the Church</h2>
{fig(P("Erasmus_Life_Timeline_Faria_2026-12-07.svg"), "The life of Erasmus on a linear scale. The birth year is shown as 1466 with the later dates noted; scholars still disagree. Figure by Faria.", "wide")}
<p>He was born in or near Rotterdam on 27 or 28 October, in 1466, 1467 or 1469. Scholars still disagree. The Stanford Encyclopedia of Philosophy gives 28 October 1469. English Wikipedia says about 1466. Topic 125 says "about 1466," which is why the lessons here carry the range. His parents were not married, and the fact of his birth followed him through the Church's rules all his life.</p>
<p>He was educated at a succession of schools in the Low Countries. At Deventer, one of the best Latin schools in the Netherlands, he began to learn Greek, then taught at a school level for the first time north of the Alps. About 1483 plague struck the city; his mother, who had moved to be near her sons, died, and then his father. The orphans were left to a guardian, who may have squandered their inheritance. In 1484 he and his brother went to a school run by the Brethren of the Common Life at 's-Hertogenbosch, where he resented the strict methods.</p>
<p>When his brother Peter entered the Augustinian canonry at Stein, which left Erasmus feeling betrayed, he, short of money and in poor health, followed him. He joined the canonry at Stein, near Gouda, in or before 1487, and made his vows in late 1488. He was ordained a priest, in 1492 or 1495, depending on the source. He later wrote, in effect, that he had joined "voluntarily but not freely," and the abuse he had in mind, the coercing or tricking of immature boys into the cloister, became one of the standing complaints of his later writing. He did not stay long. In 1493 the Bishop of Cambrai made him his Latin secretary, and in 1495, with the bishop's stipend, he went to Paris to study theology at the Collège de Montaigu. He complained of its rigors. The Wikipedia account says that in Paris he "developed a deep aversion to exclusive or excessive Aristotelianism and Scholasticism," and he supported himself by tutoring.</p>

<h2>England and the Turn to Greek</h2>
<p>In 1499 his pupil William Blount, Lord Mountjoy, took him to England, where, by his own account, the stay made him "a better horse-man, and a tolerable courtier." At Oxford he met Thomas Linacre and William Grocyn, and the Bible teacher John Colet, whose preaching was closer to the Church fathers than to the scholastics. That turned his interests, in the words of the biography, "abruptly" toward the Bible and the early Christian writers. He also met a young law student named Thomas More. When Erasmus left England his friends had given him a full purse for his studies. English customs officers confiscated the gold and silver, which left him with nothing but a night fever that lasted several months.</p>
<p>On his return to Paris he began an intense study of Greek. In April 1500 he wrote to his friend Jacob Batt: "I have turned my entire attention to Greek. The first thing I shall do, as soon as the money arrives, is to buy some Greek authors; after that, I shall buy clothes." A looser rendering is passed around as: "When I get a little money, I buy books; and if any is left, I buy food and clothes." That version is a paraphrase of the real letter, not a separate quotation.</p>
<p>Italy came next: a doctorate in theology at Turin in 1506, time at the Aldine Press in Venice (a community of over thirty Greek scholars that conducted most of its business in Greek), and study at Padua in 1508. He then went back to England, taught at Cambridge, and settled in Basel, where the printing house of Johann Froben published his books. In 1517 Pope Leo X granted the dispensations about his birth and confirmed an earlier one from Julius II (1505) that freed him from his order's control and habit. He stayed a priest and, formally, an Augustinian canon for life.</p>

<h2>The Joke: <em>The Praise of Folly</em></h2>
{pair((I("Holbein_Erasmus_of_Rotterdam_1523_Louvre.jpg"), "Hans Holbein the Younger, <em>Erasmus of Rotterdam</em>, 1523, oil on panel, Louvre, Paris. Public domain, via Wikimedia Commons."), (I("Erasmus_Novum_Instrumentum_Title_Page_1516.jpg"), "Title page of Erasmus's <em>Novum Instrumentum omne</em>, Basel, Johann Froben, 1516. Greek text and his Latin translation. Public domain, via Wikimedia Commons."))}
<p>On the long ride from Italy to England in 1509, Erasmus filled the hours thinking of his friends in London, and of one in particular. In the letter that opens the book he owns up: "the first hint, Sir, was your own surname of More, which comes as near the literal sound of the word, as you yourself are distant from the signification of it." He says he wrote it in about a week at More's house. It was printed in Paris in June 1511, by Gilles de Gourmont.</p>
<p>The conceit is that Folly, a goddess, delivers the speech, in praise of herself. She runs through every rank of Europe. She turns on lovers, scholars, princes, monks, and bishops in turn. She also has a passage on the trade in pardons: "What shall I say of such as cry up and maintain the cheat of pardons and indulgences?" She makes fun of those who "compute the time of each soul's residence in purgatory," and measure it by the number of "paltry pardons" they buy. That was 1511, six years before the Ninety-five Theses. It is the passage people point to when they say Erasmus prepared the ground.</p>
<p>Late in the book the joke turns serious. Folly begins to speak in the voice of the Gospel, and the "foolishness" of the Cross becomes the measure that makes worldly wisdom look small. The reader who came for the satire finds, at the end, a statement of faith.</p>
{fig(I("Holbein_Folly_Steps_Down_from_the_Pulpit_1515_Basel.jpg"), "Hans Holbein the Younger, <em>Folly Steps Down from the Pulpit</em>, pen and ink marginal drawing, December 1515, Kunstmuseum Basel. The last of 82 drawings by Holbein and his brother Ambrosius in the copy of <em>The Praise of Folly</em> owned by Oswald Myconius. Public domain, via Wikimedia Commons.", "wide")}

<h2>Back to the Sources</h2>
<p><b>The <em>Adages</em>.</b> His first big book, in 1500, was a collection of about 800 Latin proverbs with commentary. It was enlarged again and again: more than 3,000 by 1508, when he worked at the Aldine press in Venice, and 4,151 by the 1536 edition. The commentary is where he said what he thought. One of the sayings is the Latin ancestor of "In the land of the blind, the one-eyed man is king." The longest essay in the collection, Adage 3001, is on the saying <em>Dulce bellum inexpertis</em>: "War is sweet to those who have never tasted it."</p>
<p><b>The Greek New Testament.</b> In 1516 Froben in Basel published Erasmus's <em>Novum Instrumentum omne</em>: the Greek text of the New Testament, with a new Latin translation in a parallel column and notes. It was the first Greek New Testament to be published. The Spanish Complutensian edition had been printed in 1514, but it did not circulate until 1522. Erasmus's was rushed, and had errors, and he kept correcting it in later editions. In the front he printed the <em>Paraclesis</em>, an exhortation to read Scripture, with the line: "I would to God the plowman would sing a text of the Scripture at his plowbeam." He translated that Latin text of his own, so that anyone who read Latin could check the Vulgate against the Greek.</p>
<p>Luther read it. One of the texts he later used for his German New Testament was Erasmus's Greek. A scholar's tool became the raw material of a revolution Erasmus never wanted.</p>

<h2>The Break with Luther</h2>
<p>When Luther's theses spread in 1517 and 1518, Erasmus was already one of the best-known scholars in Europe. Critics pinned the blame on him. It is the origin of the saying that Erasmus laid the egg that Luther hatched. The line is not Erasmus's own. He reports it in his letters, in 1523 and 1524 (the sources date the letter differently: the 16 December 1524 letter to John Caesarius gives the Latin <em>Ego peperi ovum, Lutherus exclusit</em>), as something his enemies among the Franciscans were saying. His reply was that he had laid a hen's egg, and Luther had hatched a bird of quite a different breed. The same idea came out in a sharper form in 1534, when Nicholas Herborn put it that "Erasmus is Luther's father."</p>
<p>Pressed by Henry VIII and others to write against Luther, Erasmus picked a single question: free will. <em>On Free Will</em> (<em>De libero arbitrio</em>) appeared in 1524. Luther's answer, <em>On the Bondage of the Will</em> (<em>De servo arbitrio</em>), followed in late 1525, and begins with a compliment: "you are the only man of all my antagonists, who has attacked the heart of the subject, the head of the cause, instead of wearing me out with extraneous points such as the Papacy, Purgatory, Indulgences." The quarrel was never really about indulgences. It was about whether the human will can reach toward God.</p>
<table>
<tr><th style="width:14%"></th><th>Erasmus</th><th>Luther</th></tr>
<tr><td>Remedy</td><td>Go back to the sources; laugh at abuses</td><td>Go back to Scripture, with conscience bound to it</td></tr>
<tr><td>Free will</td><td>A small but real power of choice, helped by grace</td><td>The will is in bondage; salvation is entirely God's work</td></tr>
<tr><td>Church</td><td>Stay inside and reform it</td><td>Refuse Rome's authority; a new church formed around him</td></tr>
<tr><td>Temper</td><td>Irony, courtesy, hope for peace</td><td>Force, certainty, urgency</td></tr>
</table>

<h2>The Middle Way</h2>
<p>Erasmus stayed. He was pressed to choose and would not. In 1529 he left Basel for Freiburg when Basel went over to the Reformation, and returned to Basel in 1535. He died there on 12 July 1536. The Church later put his works on the Index of Forbidden Books, though most of the prohibition was lifted by 1595. He is a hard figure to place because he was loyal to the Church and hard on its abuses at the same time, and because a world that wanted camps had no use for a man who stood between them.</p>
{fig(P("Three_Lives_One_Argument_Aquinas_Erasmus_Luther_Faria_2026-12-07.svg"), "Three lives on one scale, 1200 to 1560. Aquinas stands alone on the left; Erasmus and Luther overlap on the right. Figure by Faria.", "wide")}

<h2>Quotations and Claims Checked</h2>
<table>
<tr><th style="width:30%">Claim</th><th>What the sources show</th></tr>
<tr><td>"Erasmus laid the egg that Luther hatched."</td><td>Not Erasmus's saying. In his letters he reports it as something his Franciscan opponents said, and his own reply is "I laid a hen's egg; Luther hatched a bird of quite a different breed." The date is given as 1523 in one source and as a letter of 16 December 1524 (to John Caesarius) in another. The page says "1523 and 1524."</td></tr>
<tr><td>He wrote <em>Folly</em> as a pun on Thomas More's name.</td><td>Confirmed from the dedicatory letter. The Greek <em>moria</em> is the pun.</td></tr>
<tr><td>He wrote it in a week.</td><td>His own claim in the letter, of an idea that came on the ride from Italy in 1509 and was written at More's house. Treated as his account.</td></tr>
<tr><td>Published 1511.</td><td>First printed in Paris, June 1511 (Gilles de Gourmont).</td></tr>
<tr><td>Birth year.</td><td>Disputed: 1466 (English Wikipedia, "about"), 1467 (the 1876 English edition) or 1469 (Stanford Encyclopedia). Stated as a range.</td></tr>
<tr><td>First published Greek New Testament.</td><td>Confirmed for 1516; the Complutensian text was printed in 1514 but circulated from 1522.</td></tr>
<tr><td>Erasmus's "When I get a little money, I buy books."</td><td>A loose paraphrase of a real letter to Jacob Batt, April 1500: Greek authors first, then clothes. The page uses the fuller wording.</td></tr>
<tr><td>Luther's tribute, "you are the only man of all my antagonists."</td><td>Confirmed in <em>On the Bondage of the Will</em>, in the 1823 English translation by Vaughan. Punctuation adjusted.</td></tr>
<tr><td>The <em>Paraclesis</em> plowman line.</td><td>From an anonymous English translation (Antwerp, 1529), spelling modernized.</td></tr>
<tr><td>Holbein illustrated <em>Folly</em> as a teenager.</td><td>The marginal drawings of December 1515 are by Hans Holbein the Younger and his brother Ambrosius, in a copy owned by the schoolmaster Oswald Myconius. Hans was in his late teens.</td></tr>
</table>
<h2>Six Questions</h2>
<ol>
<li>Aquinas used objections, Erasmus a joke, and Socrates irony. Which of these has ever changed your mind, and which only made you dig in?</li>
<li>Erasmus stayed inside and pressed for reform. Luther walked out. When does staying work, and when does only leaving work?</li>
<li>Folly says out loud what many people in the room were thinking. Why does a joke sometimes carry a criticism better than an argument?</li>
<li>Erasmus kept correcting his own Greek text through edition after edition. What would it take for you to publish something you knew was imperfect, and keep fixing it in public?</li>
<li>He picked one question, free will, to argue with Luther, and Luther thanked him for it. Is it a strength to pick the one question that matters, or a trap?</li>
<li>The <em>Adages</em> grew from 800 to 4,151 sayings in a lifetime. Which proverb would you add, and why?</li>
</ol>

<div class="sources">
<h2>Sources</h2>
<p>Erasmus, <em>The Praise of Folly</em>, English edition (London: Reeves and Turner, 1876), Project Gutenberg no. 30201: the dedicatory letter to Thomas More and Folly's speech on pardons and indulgences.</p>
<p>Erasmus, <em>Paraclesis</em>, anonymous English translation (Antwerp, 1529), as quoted in the <em>Novum Instrumentum</em> article, spelling modernized.</p>
<p>Martin Luther, <em>On the Bondage of the Will</em>, trans. Edward Thomas Vaughan (1823).</p>
<p>English Wikipedia: <a href="https://en.wikipedia.org/wiki/Erasmus">Erasmus</a>, <a href="https://en.wikipedia.org/wiki/The_Praise_of_Folly">The Praise of Folly</a>, <a href="https://en.wikipedia.org/wiki/Adagia">Adagia</a>, <a href="https://en.wikipedia.org/wiki/Novum_Instrumentum_omne">Novum Instrumentum omne</a>, <a href="https://en.wikipedia.org/wiki/On_the_Freedom_of_the_Will">On the Freedom of the Will</a>, checked 7 December 2026: schooling, the Stein canonry, Paris, England, Italy, the dispensations, Freiburg, and his death.</p>
<p>Stanford Encyclopedia of Philosophy, "Erasmus" (Goudriaan, 2019): the 1469 birth date. Christian History Institute and <em>Sixteenth Century Journal</em> accounts of the egg saying, for the 1523 and 1524 dates.</p>
<p>Erasmus to Jacob Batt, 12 April 1500, <em>Collected Works of Erasmus</em>, vol. 1 (1974), as quoted in the Wikiquote entry.</p>
<p>The earlier pages in this thread: <a href="https://faria.jbf.com/topics/125-why-questioning-authority-socrates-to-darwin/">Why?: Questioning Authority from Socrates to Darwin</a> and <a href="https://faria.jbf.com/topics/148-thomas-aquinas-faith-reason-and-the-summa/">Thomas Aquinas</a>.</p>
<p>Images: Hans Holbein the Younger, <em>Erasmus of Rotterdam</em> (1523), Louvre, inv. 1345; <em>Folly Steps Down from the Pulpit</em> (December 1515), Kunstmuseum Basel; title page of the <em>Novum Instrumentum omne</em> (Basel, 1516). All public domain, via Wikimedia Commons.</p>
</div>
'''
def main():
    prep()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=doc("Erasmus: The Praise of Folly and the Humanist Middle Way", BODY), base_url=str(ROOT)).write_pdf(str(OUT))
    print(OUT, OUT.stat().st_size)
if __name__ == "__main__":
    main()
