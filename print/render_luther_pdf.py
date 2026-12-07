#!/usr/bin/env python3
"""Deep-dive PDF for the 7 Dec 2026 Martin Luther lesson.
  /workspace/franzen_pdf_env/bin/python print/render_luther_pdf.py"""
from pathlib import Path
import cairosvg
from weasyprint import HTML
from aeL_common import doc, fig, pair
ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "public" / "img"; FIG = ROOT / "print" / "aeL_figures"
OUT = ROOT / "public" / "downloads" / "Martin_Luther_Theses_Worms_and_the_Reformation_Faria_Lesson_2026-12-07.pdf"
SVGS = ["Luther_Life_Timeline_Faria_2026-12-07.svg", "Three_Lives_One_Argument_Aquinas_Erasmus_Luther_Faria_2026-12-07.svg"]
def prep():
    FIG.mkdir(parents=True, exist_ok=True)
    for n in SVGS:
        src = IMG / n if (IMG / n).exists() else ROOT / "print" / "aeL_svg" / n
        cairosvg.svg2png(url=str(src), write_to=str(FIG / n.replace(".svg", ".png")), output_width=2400)
P = lambda n: f"print/aeL_figures/{n.replace('.svg','.png')}"
I = lambda n: f"public/img/{n}"
BODY = f'''
<p class="kicker">faria.jbf.com · jbf@jbf.com · <a href="https://faria.jbf.com/topics/150-martin-luther-theses-worms-and-the-reformation/">https://faria.jbf.com/topics/150-martin-luther-theses-worms-and-the-reformation/</a></p>
<h1>Martin Luther: The Theses, Worms, and the Reformation</h1>
<p class="lede">On 31 October 1517, a monk mailed a letter. Whether he also hammered a nail is the least interesting thing about that day.</p>
<p>A deep dive for the lesson of 7 December 2026. The web page is the short version. This sheet follows Luther from a copper-mining family to the Diet of Worms, through the German Bible, into the two pamphlets that have to be answered for, and home to Katharina. It takes up the third of three names from <a href="https://faria.jbf.com/topics/125-why-questioning-authority-socrates-to-darwin/">Why? Questioning Authority from Socrates to Darwin</a>, and follows <a href="https://faria.jbf.com/topics/148-thomas-aquinas-faith-reason-and-the-summa/">Thomas Aquinas</a> and <a href="https://faria.jbf.com/topics/149-erasmus-praise-of-folly-and-the-humanist-middle-way/">Erasmus</a>.</p>

<h2>The Short Version</h2>
<ul>
<li><b>Letter.</b> On 31 October 1517 Luther sent Archbishop Albert of Mainz a letter with ninety-five propositions on indulgences. Within weeks, printers had set them in type.</li>
<li><b>Door.</b> The story of the nail rests on one man who was not there, and historians still divide on it.</li>
<li><b>Worms.</b> On 18 April 1521 he refused to recant: "my conscience is captive to the Word of God." "Here I stand" is probably a later embellishment.</li>
<li><b>Bible.</b> At the Wartburg he translated the New Testament into German. It was not the first German Bible, but it set the standard.</li>
<li><b>Record.</b> The same man wrote <em>Against the Murderous, Thieving Hordes of Peasants</em> (1525) and <em>On the Jews and Their Lies</em> (1543). The honest record keeps all of it.</li>
</ul>

<h2>The Monk</h2>
{fig(P("Luther_Life_Timeline_Faria_2026-12-07.svg"), "The life of Luther on a linear scale. Figure by Faria.", "wide")}
<p>Martin Luther was born on 10 November 1483 in Eisleben, in the county of Mansfeld. His family worked in the copper trade. He studied law at Erfurt. On 2 July 1505, caught in a thunderstorm, he cried out, "Help! Saint Anna, I will become a monk!" On 17 July 1505 he entered the Augustinian monastery at Erfurt. A friend blamed his sadness over the deaths of two friends; his father was furious over what he saw as a waste of Luther's education. At the farewell supper Luther said, "This day you see me, and then, not ever again."</p>
<p>The cloister did not calm him. He gave himself to fasting, long prayers and frequent confession, and described the time as one of deep despair: "I lost touch with Christ the Savior and Comforter, and made of him the jailer and hangman of my poor soul." His superior, Johann von Staupitz, concluded he needed work to distract him from excessive introspection and ordered him to pursue an academic career. He was ordained in Erfurt on 3 April 1507, began teaching at Wittenberg in 1508, and took his doctorate in Bible in 1512. From there he lectured on the Psalms and Romans, partly with Erasmus's new annotated New Testament in hand.</p>
<p>His argument with the scholastics came first. On 4 September 1517, eight weeks before the theses, he presided over a Disputation Against Scholastic Theology. Thesis 41 says "Virtually the entire Ethics of Aristotle is the worst enemy of grace." Thesis 50 says "the whole Aristotle is to theology as darkness is to light." That is a direct hit on the marriage of Aristotle and theology in the tradition of Aquinas. That earlier debate is far less known than the one that followed.</p>

<h2>The Letter</h2>
{fig(I("Luther_Ninety_Five_Theses_Nuremberg_Hoeltzel_1517_Berlin_State_Library.jpg"), "Martin Luther, <em>The Ninety-five Theses</em>, printed in Nuremberg by Hieronymus Höltzel, 1517. Berlin State Library. Public domain, via the World Digital Library (Library of Congress) and Wikimedia Commons.", "tall")}
<p>The target was the indulgence, the paper pardon sold to shorten a soul's time in purgatory. A special indulgence was being preached by the Dominican Johann Tetzel to help pay for the rebuilding of St. Peter's in Rome, and Archbishop Albert of Mainz, deeply in debt, had to contribute money to it. A rhyme is attributed to Tetzel: when the coin in the coffer rings, the soul from purgatory springs. It is attributed, not documented.</p>
<p>On 31 October 1517 Luther wrote to Albert and enclosed ninety-five propositions for a university debate. He wrote to Bishop Jerome Schulz of Brandenburg too. The Latin propositions were meant for scholars. The first reads: "When our Lord and Master Jesus Christ said, 'Repent,' he willed the entire life of believers to be one of repentance." Thesis 86 asks why the pope, richer than Crassus, does not build St. Peter's with his own money. Albert did not reply. He had the theses checked for heresy and in December 1517 forwarded them to Rome.</p>
<p>What happened next is a story about the press. Within weeks, printers in Leipzig, Nuremberg and Basel had set the theses in type, in three editions. They are estimated at about 300 copies each. A German translation followed in January 1518. A debate meant for scholars was suddenly in the street.</p>

<h2>The Door</h2>
{fig(I("Pauwels_Luther_Posting_the_Ninety_Five_Theses_1872.jpg"), "Ferdinand Pauwels, <em>Luther Posting the Ninety-five Theses</em>, 1872. A later picture of the traditional story, not a record of the day. Public domain, via Wikimedia Commons.", "wide")}
<p>The picture most people carry is Luther at the church door in Wittenberg, hammering up the theses. The picture above was painted 355 years after the date. It shows the legend, not a record.</p>
<p>The story rests on Philip Melanchthon, Luther's colleague, who was not yet in Wittenberg in 1517 and who told it later. In the 1960s the Catholic historian Erwin Iserloh argued that no posting took place and that Luther sent the theses only to Albert and to the bishop of Brandenburg. Roland Bainton had accepted the story. University custom did call for posting theses on a church door, so it could have happened. Luther himself always said he had gone through proper channels. What is certain is the letter, and that no Wittenberg printing of the theses has survived.</p>

<h2>From Debate to Break</h2>
<p>In October 1518 Luther was questioned by Cardinal Cajetan at Augsburg for three days, and the hearing turned into a shouting match. In June and July 1519 the theologian Johann Eck, who was determined to expose Luther's teaching in public, staged a disputation at Leipzig and invited Luther to speak. Luther's boldest assertion was that neither popes nor church councils were infallible. Eck called him a new Jan Hus, a reference to the Czech reformer burned at the stake in 1415. In 1520 he published three of his best-known works: <em>To the Christian Nobility of the German Nation</em>, <em>On the Babylonian Captivity of the Church</em>, and <em>On the Freedom of a Christian</em>.</p>
<p>On 15 June 1520 Pope Leo X's bull <em>Exsurge Domine</em> warned Luther that he risked excommunication unless he recanted forty-one sentences drawn from his writings within sixty days. Luther publicly set fire to the bull and the canon-law books in Wittenberg on 10 December 1520. He was excommunicated on 3 January 1521, in the bull <em>Decet Romanum Pontificem</em>. The Catholic Church has never lifted that excommunication, although the Lutheran World Federation and the Catholic Church (in 1999) and the Methodists (in 2006) have since agreed on a "common understanding of justification by God's grace through faith in Christ."</p>

<h2>Worms</h2>
{fig(I("Anton_von_Werner_Luther_at_the_Diet_of_Worms_1877.jpg"), "Anton von Werner, <em>Luther at the Diet of Worms</em>, 1877, Staatsgalerie Stuttgart. Painted 356 years after the event. Public domain, via Wikimedia Commons.", "wide")}
<p>In April 1521 the young emperor Charles V summoned Luther to the Diet of Worms, under a promise of safe conduct. Shown a pile of his books and asked whether he would take them back, Luther asked for a day. On 18 April 1521 he answered, first in German and then in Latin: "Unless I am convinced by the testimony of the Scriptures or by clear reason ... my conscience is captive to the Word of God. I cannot and will not recant anything, since it is neither safe nor right to go against conscience. May God help me. Amen."</p>
<p>"Here I stand, I cannot do otherwise" is the sentence people remember, and it is the weak one. It is not in Luther's own Latin notes, which have only "God help me." It is not in Spalatin's notes or in the first official record of the hearing. It appears in early printed versions and in later German prints. Historians divide. Bainton thought the listeners might simply have been too moved to write it down. Lyndal Roper put it fairly: if he did not say it, it soon became famous, and it fits the spirit of the day. The refusal itself is certain.</p>
<p>In May the Edict of Worms outlawed him. On the road home, on 4 May 1521, masked riders took him: a rescue arranged by his own prince, Frederick the Wise. At the Wartburg castle he lived under the name "Junker Jörg" and called it "my Patmos." There he translated the New Testament into German, one of his sources being Erasmus's Greek. The "September Testament" was published in September 1522; the whole Bible followed in 1534. In March 1522 he left the Wartburg and returned to Wittenberg, where in eight sermons beginning on Invocavit Sunday he preached against the use of violence to promote the gospel.</p>
<p>It was not the first German Bible. Printed German Bibles go back to the Mentelin Bible, printed in Strasbourg in 1466, and several others followed before Luther. What Luther's did was set a standard of German. It also ran on the press that had carried the theses.</p>

<h2>The Dark Side</h2>
<p><b>The peasants.</b> In 1525, peasants across Germany rose against their lords. Luther sympathized with some of their grievances. His <em>Admonition to Peace</em>, published on 19 April 1525, put the blame on the princes: "we have no one on earth to thank for this disastrous rebellion except you princes and lords." But when the violence spread he wrote <em>Against the Murderous, Thieving Hordes of Peasants</em>, in which he urged the nobles: "Let everyone who can, smite, slay, and stab, secretly or openly." The rebels were crushed at Frankenhausen on 15 May 1525, by the forces of Philip of Hesse and Duke George of Saxony. Many rebels felt betrayed.</p>
<p><b>The Jews.</b> <em>On the Jews and Their Lies</em> was written in 1543, a treatise of about 65,000 words. In his earlier period, until about 1537, Luther had wanted to convert Jews. In this book he turned against them and urged their persecution: that synagogues and schools be set on fire, prayer books destroyed, rabbis forbidden to preach, Jewish homes burned, and property and money confiscated. Later writers drew the line from it to the twentieth century: the book became widely popular among Nazi supporters, and many Lutheran churches have since denounced it. On 18 April 1994 the Evangelical Lutheran Church in America declared that it rejects "this violent invective" and deplores its use by modern anti-Semites.</p>
<p>A fair lesson on Luther holds all of this beside the rest. The conscience that said "I cannot and will not recant" is the same conscience that wrote these pages, and it is why the second question below is the hard one.</p>

<h2>Katharina, and a Home</h2>
{pair((I("Cranach_Katharina_von_Bora_1526_Wartburg.jpg"), "Lucas Cranach the Elder, <em>Katharina von Bora</em>, 1526, Wartburg Foundation, Eisenach. Public domain, via Wikimedia Commons."), (I("Cranach_Martin_Luther_1528_Veste_Coburg.jpg"), "Lucas Cranach the Elder, <em>Martin Luther</em>, 1528, Kunstsammlungen der Veste Coburg. Public domain, via Wikimedia Commons."))}
<p>Katharina von Bora, a nun, was one of twelve nuns who left the Cistercian convent at Nimbschen on Holy Saturday, 4 April 1523, smuggled out in a merchant's wagon among herring barrels. She and Luther were engaged on 13 June 1525; she was twenty-six and he was forty-one. Luther wrote to a friend that, "suddenly, and while I was occupied with far different thoughts, the Lord has plunged me into marriage." He said the marriage would please his father, rile the pope, make the angels laugh and the devils weep. They had six children and lived in the former Augustinian monastery in Wittenberg, the Black Cloister. He wrote catechisms in 1529, and hymns, among them "A Mighty Fortress Is Our God." He died in Eisleben on 18 February 1546, aged 62.</p>
<p>The line from Socrates to Worms is easy to draw. <a href="https://faria.jbf.com/topics/146-socrates-courage-trial-and-death/">Socrates</a> refused to stop asking. Luther refused to unsay what his conscience held. The difference is that a prince stood behind Luther.</p>
{fig(P("Three_Lives_One_Argument_Aquinas_Erasmus_Luther_Faria_2026-12-07.svg"), "Three lives on one scale, 1200 to 1560. Figure by Faria.", "wide")}

<h2>Quotations and Claims Checked</h2>
<table>
<tr><th style="width:30%">Claim</th><th>What the sources show</th></tr>
<tr><td>Luther nailed the theses to the Wittenberg door on 31 October 1517.</td><td>Debated. The story rests on Melanchthon, who was not in Wittenberg in 1517. Iserloh argued that no posting took place; Bainton accepted it. Certain: the letter to Albert, dated 31 October 1517, with the theses. No Wittenberg printing has survived.</td></tr>
<tr><td>"Here I stand, I cannot do otherwise."</td><td>Probably a later embellishment. It is not in Luther's own Latin notes, which have only "God help me." It appears in early printed versions. Bainton thought it might be genuine; Roper's view is that it became famous either way.</td></tr>
<tr><td>"Unless I am convinced by the testimony of the Scriptures ..."</td><td>The core of the refusal is certain. The English is the standard translation, with an ellipsis. He spoke in German and then in Latin.</td></tr>
<tr><td>Tetzel's rhyme about the coin in the coffer.</td><td>Attributed, not documented.</td></tr>
<tr><td>The ninety-five theses were meant for the public.</td><td>No. They were Latin propositions for a university debate. The German translation came in January 1518.</td></tr>
<tr><td>Luther's was the first German Bible.</td><td>No. Printed German Bibles go back to the Mentelin Bible (Strasbourg, 1466). His set a standard of German.</td></tr>
<tr><td>Luther burned the papal bull.</td><td>Confirmed: 10 December 1520 in Wittenberg, defended in <em>Why the Pope and His Recent Book Are Burned</em>.</td></tr>
<tr><td>"Smite, slay, and stab."</td><td>Confirmed in <em>Against the Murderous, Thieving Hordes of Peasants</em>. His earlier <em>Admonition to Peace</em> (19 April 1525) blamed the princes.</td></tr>
<tr><td>The ELCA declaration.</td><td>18 April 1994: rejects "this violent invective" and deplores its use by anti-Semites.</td></tr>
<tr><td>The 1517 theses as the end of Aristotle in theology.</td><td>No. The attack on Aristotle was in the debate of 4 September 1517. The Ninety-five Theses were about indulgences.</td></tr>
<tr><td>Katharina in a herring barrel.</td><td>She was one of twelve nuns who left Nimbschen on 4 April 1523, hidden among herring barrels in a merchant's wagon. Accounts agree on the herring; "in a barrel" is a loose retelling.</td></tr>
</table>
<h2>Six Questions</h2>
<ol>
<li>"Here I stand" is probably a later line, yet we trust the refusal. What does a famous sentence add to a true event, and what does it take away?</li>
<li>Luther's conscience, bound to Scripture, was right to refuse at Worms. It was also the conscience that wrote against the peasants and the Jews. Does a conscience bound to a text protect against that, or sometimes feed it?</li>
<li>The theses were meant for a room of scholars and ended up in a street. Who controls what happens to your words once they are printed?</li>
<li>Luther wrote that the princes were to blame for the peasants' war and then urged the nobles to slaughter the peasants. What does it take to hold both in view?</li>
<li>He was saved at the Wartburg by a prince's staged kidnapping. How much of what we call individual courage depends on someone else's protection?</li>
<li>Erasmus wanted the Church cleaned and Luther left it. With hindsight, which was the more effective? Which was braver?</li>
</ol>

<div class="sources">
<h2>Sources</h2>
<p>English Wikipedia, checked 7 December 2026: <a href="https://en.wikipedia.org/wiki/Martin_Luther">Martin Luther</a> (life, Erfurt, Staupitz, Cajetan, Eck and Leipzig, Exsurge Domine, excommunication, Wartburg, catechisms, death); <a href="https://en.wikipedia.org/wiki/Ninety-five_Theses">Ninety-five Theses</a> (letter, printings, the door debate); <a href="https://en.wikipedia.org/wiki/Johann_Tetzel">Johann Tetzel</a>; <a href="https://en.wikipedia.org/wiki/Katharina_von_Bora">Katharina von Bora</a>; <a href="https://en.wikipedia.org/wiki/Against_the_Murderous,_Thieving_Hordes_of_Peasants">Against the Murderous, Thieving Hordes of Peasants</a>; <a href="https://en.wikipedia.org/wiki/On_the_Jews_and_Their_Lies">On the Jews and Their Lies</a>; <a href="https://en.wikipedia.org/wiki/Bible_translations_into_German">Bible translations into German</a> (the Mentelin Bible, 1466).</p>
<p>Luther, <em>Disputation Against Scholastic Theology</em> (4 September 1517), theses 41 and 50, <em>Luther's Works</em>, vol. 31, English text.</p>
<p>The two sides of the door debate (Erwin Iserloh and Roland Bainton) and the views of Bainton and Lyndal Roper on "Here I stand," as reported in the English Wikipedia articles on the Ninety-five Theses and on the Diet of Worms. The original works were not consulted.</p>
<p>Evangelical Lutheran Church in America, <em>Declaration of the ELCA to the Jewish Community</em>, 18 April 1994.</p>
<p>Erasmus, Thomas Aquinas and Socrates: <a href="https://faria.jbf.com/topics/149-erasmus-praise-of-folly-and-the-humanist-middle-way/">Erasmus</a>, <a href="https://faria.jbf.com/topics/148-thomas-aquinas-faith-reason-and-the-summa/">Aquinas</a>, <a href="https://faria.jbf.com/topics/146-socrates-courage-trial-and-death/">Socrates: Courage, the Trial, and the Cup</a>, <a href="https://faria.jbf.com/topics/125-why-questioning-authority-socrates-to-darwin/">Why? Questioning Authority from Socrates to Darwin</a>.</p>
<p>Images: <em>The Ninety-five Theses</em>, Nuremberg, Hieronymus Höltzel, 1517, Berlin State Library, via the World Digital Library (Library of Congress); Ferdinand Pauwels, <em>Luther Posting the Ninety-five Theses</em> (1872); Anton von Werner, <em>Luther at the Diet of Worms</em> (1877), Staatsgalerie Stuttgart; Lucas Cranach the Elder, <em>Katharina von Bora</em> (1526), Wartburg Foundation, and <em>Martin Luther</em> (1528), Kunstsammlungen der Veste Coburg. All public domain, via Wikimedia Commons.</p>
</div>
'''
def main():
    prep()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=doc("Martin Luther: The Theses, Worms, and the Reformation", BODY), base_url=str(ROOT)).write_pdf(str(OUT))
    print(OUT, OUT.stat().st_size)
if __name__ == "__main__":
    main()
