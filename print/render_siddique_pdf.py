#!/usr/bin/env python3
"""Deep-dive PDF for the 10 Dec 2026 lesson on Ambassador M. Osman Siddique. Run with:
  /workspace/franzen_pdf_env/bin/python print/render_siddique_pdf.py"""
from pathlib import Path
import cairosvg
from weasyprint import HTML
from siddique_common import doc, fig, pair
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public" / "downloads" / "Osman_Siddique_Leaps_of_Faith_Dhaka_to_Fiji_Faria_Lesson_2026-12-10.pdf"
SVGS = ["Osman_Siddique_Timeline_1950_to_2024_Faria_2026-12-10.svg", "Osman_Siddique_Four_Places_Map_Faria_2026-12-10.svg"]
FIG = ROOT / "print" / "siddique_figures"
def prep():
    FIG.mkdir(parents=True, exist_ok=True)
    for n in SVGS:
        cairosvg.svg2png(url=str(ROOT / "public" / "img" / n), write_to=str(FIG / n.replace(".svg", ".png")), output_width=2600)
P = lambda n: f"print/siddique_figures/{n.replace('.svg','.png')}"
I = lambda n: f"public/img/{n}"
URL = "https://faria.jbf.com/topics/152-osman-siddique-leaps-of-faith-dhaka-to-fiji/"
BODY = f'''
<p class="kicker">faria.jbf.com · jbf@jbf.com · <a href="{URL}">{URL}</a></p>
<h1>Ambassador M. Osman Siddique: Leaps of Faith, from Dhaka to Fiji</h1>
<p class="lede">On 17 August 1999, the first Muslim ever to serve as an American ambassador took the oath of office on two books: the Qur'an, and a Bible his wife, Catherine, had brought along.</p>
<p>A deep dive for the lesson of 10 December 2026. The web page is the short version. This sheet follows Siddique from Dhaka through the 1971 war, Indiana, and a Washington business, to the ambassador's residence in Suva and the coup of 2000, then adds the checked claims, the pictures, and the sources. Jeff has ordered Siddique's memoir, <em>Leaps of Faith: An Immigrant's Odyssey of Struggle, Success, and Service to His Country</em> (Transcon Publishing, 2020), with a foreword by President Bill Clinton. His reading notes on the book and the foreword will be added to the web page when the book arrives.</p>

<h2>The Short Version</h2>
<ul>
<li><b>Dhaka.</b> Born in 1950 in East Pakistan. As a Dhaka University student he survived the "Black Night" of 25 March 1971, when the Pakistani army attacked the campus.</li>
<li><b>Bloomington.</b> He arrived at Indiana University in late summer 1972, where Herman B Wells was among the first to greet him, and earned a Kelley MBA in 1974.</li>
<li><b>Washington.</b> In 1976 he founded ITI/Travelogue, a corporate travel company. He became a U.S. citizen on 17 October 1985.</li>
<li><b>Suva.</b> Sworn in on 17 August 1999 as ambassador to Fiji, Tonga, Tuvalu and Nauru. On 19 May 2000 a coup seized Fiji's parliament.</li>
<li><b>The book.</b> His memoir came out in 2020 with Clinton's foreword. In March 2024 President Biden named him to the National Security Education Board.</li>
</ul>


<h2>The Name</h2>
<p>The surname comes from the Arabic <em>ṣiddīq</em>, "the truthful" or "the one who always tells the truth." It was the honorific of Abu Bakr, the Prophet Muhammad's closest companion and the first caliph. In Bengali and other South Asian usage the name is often written Siddique or Siddiqui.</p>

<h2>A Family of Scholars</h2>
<p>His father, Dr. Muhammad Osman Ghani (1912–1989), was born in a village in Kishoreganj and was the son of a farmer. He chose education. He took a master's in biochemistry at Dhaka University in 1935 and a PhD in agricultural chemistry at the University of London in 1938. He became the first vice-chancellor of the East Pakistan Agricultural University (now Bangladesh Agricultural University) in 1961, and the 11th vice-chancellor of Dhaka University, serving from 1963 to 1969. In 1979 he was elected to the Bangladesh parliament as an independent.{{ }}</p>
<p>The family valued American education. "My father worked frequently with American universities, setting up Dhaka University's first business school in collaboration with Indiana University," Siddique writes. Through that work both men came to know Herman B Wells, the long-serving president and later chancellor of IU. Indiana University reports that five members of Ghani's family earned doctorates, three became university vice-chancellors, and one an education minister. Siddique's brothers include M. O. Yousuf, also a Kelley MBA, and Dr. M. Osman Faruk, Bangladesh's education minister from 2001 to 2006.</p>

{pair((I("Osman_Siddique_Portrait_c2020.jpg"), "M. Osman Siddique, about 2020. Photograph by Panteha Deljouei, CC BY-SA 4.0, via Wikimedia Commons."), (I("Bill_Clinton_Official_Portrait_White_House.jpg"), "Official portrait of President Bill Clinton, who nominated Siddique in 1999 and wrote the foreword to his memoir. White House Photograph Office, public domain, via Wikimedia Commons."))}

<h2>Dhaka, 1971: The Black Night</h2>
<p>On the night of 25 March 1971 the Pakistani army launched Operation Searchlight to crush the Bengali movement for autonomy in East Pakistan. Troops surrounded the Dhaka University campus and attacked its halls. Hundreds of students, teachers and staff were killed. Siddique was a student there and survived. The war that followed ended in December 1971 with the independence of Bangladesh.</p>
<p>His father, though serving as Pakistan's ambassador to Tanzania, sided with the Bengalis, and the family fled to England. In a 2021 interview Siddique said the war "has left an indelible scar in my memory. Nothing justifies the killing of innocent people by an organized force."</p>
{pair((I("Curzon_Hall_University_of_Dhaka_2024.jpg"), "Curzon Hall, University of Dhaka, 2024. Photograph by Tarunsamanta, CC BY-SA 4.0, via Wikimedia Commons."), (I("Monument_Martyred_Teachers_Dhaka_University_1971.jpg"), "Monument to the teachers and officials of Dhaka University killed in the 1971 liberation war. Photograph by Nurunnaby Chowdhury (Hasive), 2018, CC BY-SA 4.0, via Wikimedia Commons."))}

<h2>Bloomington, 1972: A Welcome in the Heartland</h2>
<p>In late summer 1972 Siddique arrived at Indiana University Bloomington. Wells was among the first to greet him. "When I met Dr. Wells, I was struck by his graciousness and kindness," he wrote. Years later, when Siddique was appointed ambassador, Wells wrote to him: "I'm delighted that your education here prepared you for such an illustrious career... I know you will be a credit to both our country and the university." Siddique calls the letter one of his prized possessions.</p>
<p>One story from those years shows the welcome. A fellow MBA student, Mike Winski, invited him to his family's Thanksgiving in northern Indiana. As they drove, they sang along to the Seals and Crofts song "Summer Breeze" while snowflakes fell. "Mike's was a Jewish family and their welcome of me to their dinner table as a Muslim was touching," Siddique wrote. "It was an extraordinary introduction to an American holiday that I have loved ever since."</p>
<p>He earned his MBA at the Kelley School in 1974.</p>
{fig(I("Sample_Gates_Indiana_University_Bloomington_2010.jpg"), "The Sample Gates, Indiana University Bloomington, 2010. Photograph by the IU IT Communications Office, CC BY 2.0, via Wikimedia Commons.", "wide")}

<h2>Washington: The Entrepreneur and the Citizen</h2>
<p>After a brief stint with MetLife, he founded ITI/Travelogue, Inc. in 1976, a corporate travel management company. The State Department later described it as "one of the top minority-owned businesses in the metropolitan Washington, D.C., area and one of the largest travel management companies in the nation." In 1994 it won a FasTrack award for fast-growing Washington-area companies, and Siddique was twice a finalist for <em>Inc.</em> magazine's Entrepreneur of the Year. He was also a founding member of CorpNet International, a consortium of travel management companies.</p>
<p>On 17 October 1985 he became a U.S. citizen. The memoir reflects on what that meant:</p>
<blockquote><p>Unlike the majority of Americans, the privilege was not conferred upon me at birth; I had to seek it out. Like anything you have to work for, the privilege meant a lot to me. I had a deep sense of what it meant to be an American... In America, anybody from anywhere, going through the proper channels, can become an American.</p></blockquote>
<p>Before the ambassadorship he served on presidential delegations, including the White House Conference on Travel and Tourism, and on the National Democratic Institute's observer delegation to Bangladesh's 1996 parliamentary elections.</p>

<h2>The Two-Book Oath, 1999</h2>
<p>On 28 May 1999 the White House announced the president's intent to nominate Siddique as ambassador to Fiji, Nauru, Tonga and Tuvalu. The Senate confirmed him on 5 August; Republican Senator John Warner introduced him. He was sworn in on 17 August 1999, with Under Secretary of State Thomas Pickering presiding.</p>
<p>The State Department's release said he was "the first Muslim to be appointed to represent the United States abroad as an Ambassador," and that Siddique "said he believes he is the first American ambassador of the Islamic faith to take the oath of office with his hand on the Holy Koran. The Christian Bible is traditionally used to swear in U.S. officials and Siddique said his wife, Catherine Mary Siddique, provided one for the ceremony." AFP reported that he "took the oath of office on both a Bible and the Qoran." Pickering called him "the very first ambassador of South Asian origin."</p>
<p>There is one wrinkle in the "first Muslim" claim. Robert D. Crane, a convert to Islam, says he was appointed ambassador to the United Arab Emirates in 1981, but the State Department's list of chiefs of mission to the UAE does not include him, so he does not appear to have taken up the post. The careful wording is the State Department's own: the first Muslim <em>appointed to represent</em> the United States abroad as an ambassador, and the first to serve.</p>
<p>Seven years later the two-book oath came up again. In late 2006, when Keith Ellison became the first Muslim elected to Congress and said he would use the Qur'an for his ceremonial oath, a national controversy followed. Siddique's 1999 swearing-in was cited in the debate as a precedent. On 4 January 2007 Ellison used a Qur'an once owned by Thomas Jefferson.</p>

<h2>Suva: The Dream Post</h2>
<p>The publisher's blurb captures his expectations: "When he was appointed ambassador to Fiji, M. Osman Siddique imagined waving the U.S. flag with one hand while holding a piña colada in the other. How could he have known the dream job would land him in the middle of a paramilitary coup?"</p>
<p>He presented his credentials in Fiji on 13 September 1999, in Tonga on 22 September, in Nauru on 19 October, and in Tuvalu on 29 November, all while resident at Suva. The welcome was not simple. In a 2021 interview he said the Fijian government "expressed some reservations about my appointment because of my ethnicity," and that "the Clinton White House stood firm." He set out to represent "all Americans for all Fijians."</p>
<p>In March 2000 he joined President Clinton's official delegation to Bangladesh and India. The White House list names him as "Osman Siddique, U.S. Ambassador to Fiji"; the chief of protocol on the trip was Ambassador Mary Mel French. In Dhaka on 20 March, Clinton said: "our country has been greatly enriched by the presence of Bangladeshis, and we have many Bangladeshi-American citizens. One of them is here with me today, Osman Siddique, who's our Ambassador to Fiji."</p>


<h2>The Coup, 19 May 2000</h2>
<p>Three days before the coup, Siddique met Prime Minister Mahendra Chaudhry about an investment opportunity with the Outrigger hotel group. The excerpt on his site recalls him urging the prime minister to recognize the opposition in parliament:</p>
<blockquote><p>At one point, I told him, "Mr. Prime Minister, your forefathers came to this country from India as indentured laborers only about a hundred years ago. How historic and wonderful it is to see that the people of Fiji have given you this golden opportunity to govern for a term of five years. Please take your time fixing any of your past inequalities."... Three days later, that Friday morning, May 19, 2000, when parliament was in full session and the prime minister and his entire cabinet were in attendance, the fate of Fiji would change dramatically.</p></blockquote>
<p>On 19 May 2000, the first anniversary of Chaudhry's election, armed men led by the businessman George Speight stormed parliament and took Chaudhry, Fiji's first Indo-Fijian prime minister, and most of his cabinet hostage. Outside, mobs looted and burned Indo-Fijian shops in Suva. Speight claimed to have revoked the 1997 constitution. At bottom the crisis was about race and power between indigenous Fijians and Indo-Fijians.</p>
<p>The hostages were held for 56 days, until 13 July. On 29 May the army commander, Commodore Frank Bainimarama, assumed executive authority and declared martial law, and the next day the military revoked the 1997 constitution. An unelected interim government followed. On 8 July the United States recalled Siddique for consultations, deploring "both hostage taking and efforts to deny political rights to citizens of Fiji."</p>
<p>Then a farmer named Chandrika Prasad, forced off his land by the violence, sued. On 15 November 2000 the High Court ruled that the 1997 constitution had never been lawfully overturned. The interim government appealed, and on 1 March 2001 the Court of Appeal agreed. Fiji held elections under the restored constitution from 25 August to 1 September 2001.</p>
{fig(I("Fiji_Parliament_Complex_Veiuto_Suva_2008.jpg"), "The Fiji Parliament complex at Veiuto, Suva, opened in 1992 and designed in the form of a traditional Fijian house. Photograph by Tim O'Shea, 2008, CC BY 2.0, via Wikimedia Commons.", "mid")}

<h3>What Siddique Did</h3>
<p>In an interview with the ABC's <em>Four Corners</em>, Siddique said he and others had warned Chaudhry of the danger: "I had tried to tell, and a lot of people tried to tell – publicly and privately – Mr. Chaudhry, you know, the sensitive nature of the situation. But I guess it falls on deaf ears." He said the United States and other countries offered help, including "hostage negotiation teams and training," which Fiji declined, preferring to resolve the problem its own way. In December 2000 he put the economic case for democracy: "Investment in Fiji will not take place unless democracy is re-established in the country."</p>
<p>The memoir tells a night rescue. Past midnight a friend, Lynne, called: her house was caught in a crossfire, and armed men were about to break through her gate. Siddique drove there himself in the embassy's armored car, nicknamed the "Yank Tank," through army and rebel lines "with blinkers on, horns blazing, and with American flags in full sight."</p>
<p>Clinton's foreword, as quoted by Indiana University: "Osman handled the largely race-related crisis with deft and diplomacy," and his "leadership demonstrated to the Fijian people what America stood for." Clinton also wrote: "It's refreshing in this age of divisiveness to read the words of a man with an open mind and a good heart. But what shines forth the brightest in this memoir is Osman's unwavering faith – in himself, in his community, and, most assuredly, in his country."</p>
<p>Siddique left his post on 30 June 2001, weeks before the elections.</p>

<h2>After Fiji</h2>
<ul>
<li><b>Politics.</b> In 2004 he campaigned for John Kerry among Asian American and Muslim American voters. He later served as senior adviser to South Asians for Biden.</li>
<li><b>Boards.</b> In 2011 Secretary of State Hillary Clinton appointed him a trustee of the East-West Center in Hawaii. In March 2024 President Biden announced his intent to appoint him to the National Security Education Board, one of six presidential appointees on the 14-member board.</li>
<li><b>The memoir.</b> <em>Leaps of Faith</em> was released in July 2020. It includes chapters on the South Pacific and the coup, and a chapter on his friendship with Senator Ted Kennedy.</li>
<li><b>Home.</b> He and Catherine live in McLean, Virginia. They have four children: Omar, Julene, Leila and Zachary.</li>
</ul>

{fig(P("Osman_Siddique_Four_Places_Map_Faria_2026-12-10.svg"), "The numbers follow the order of his moves after his family left Bangladesh by way of England. Figure by Faria.", "wide")}

{fig(P("Osman_Siddique_Timeline_1950_to_2024_Faria_2026-12-10.svg"), "M. Osman Siddique, 1950 to 2024, on a linear scale. The rust marks are the Black Night, the two-book oath, and the Fiji coup. Figure by Faria.", "wide")}

<h2>Claims Checked</h2>
<table>
<tr><th style="width:32%">Claim</th><th>What the sources show</th></tr>
<tr><td>Born 1950 in East Pakistan (Dhaka).</td><td>Confirmed. Office of the Historian: "M. Osman Siddique (1950–)". The State Department's 1999 release says he was born in Dhaka.</td></tr>
<tr><td>His father led Dhaka University and was Pakistan's ambassador to Tanzania, and later a member of the Bangladesh parliament.</td><td>Confirmed. Banglapedia: vice-chancellor of Dhaka University 1963–1969, elected to parliament as an independent in 1979. IU news: serving as Pakistan's ambassador to Tanzania in 1971, he sided with the Bengalis.</td></tr>
<tr><td>Brothers M. O. Yousuf (Kelley MBA) and Dr. M. Osman Faruk (education minister).</td><td>Confirmed. IU news for Yousuf; Wikipedia for Faruk, education minister 2001–2006.</td></tr>
<tr><td>Survived the "Black Night" of 25 March 1971; the family fled to England.</td><td>Confirmed by IU news.</td></tr>
<tr><td>Arrived at IU in late summer 1972; Wells, then chancellor, greeted him; MBA 1974; brief stint at MetLife; founded ITI/Travelogue in 1976; citizen 17 October 1985.</td><td>Confirmed by IU news and the State Department release.</td></tr>
<tr><td>Nominated 27 May 1999.</td><td>Small discrepancy. The State Department release says "nominated by President Clinton on May 27, 1999." The White House release announcing his intent to nominate is dated 28 May 1999. The page says "late May 1999."</td></tr>
<tr><td>Introduced to the Senate by Republican Senator John Warner; confirmed 5 August 1999; sworn in 17 August 1999.</td><td>Confirmed (Wikipedia, citing the Senate Daily Digest; State Department release).</td></tr>
<tr><td>Took the oath on two books.</td><td>Confirmed. AFP: "on both a Bible and the Qoran." The State Department says his hand was on the Qur'an and that his wife provided a Bible.</td></tr>
<tr><td>The first Muslim U.S. ambassador.</td><td>The State Department's wording, 1999. Robert D. Crane says he was appointed to the UAE in 1981, but he is not on the State Department's list of chiefs of mission there. Treat it as the official claim, with that caveat.</td></tr>
<tr><td>Credentials Fiji 13 September 1999; left post 30 June 2001; resident at Suva.</td><td>Confirmed by the Office of the Historian.</td></tr>
<tr><td>Chief of protocol on Clinton's 2000 trip to Bangladesh and India.</td><td><b>Not supported.</b> The White House delegation list names "Mary Mel French, Chief of Protocol" and "Osman Siddique, U.S. Ambassador to Fiji." The Atlantic Council calls him "a member of his Cabinet Delegation." Wikipedia's phrase "as the chief of protocol for his delegation" is misleading. The page says he joined the official delegation as ambassador to Fiji.</td></tr>
<tr><td>Met the prime minister three days before the coup about an Outrigger opportunity.</td><td>Confirmed by the book excerpt on osmansiddique.com: "Three days later, that Friday morning, May 19, 2000."</td></tr>
<tr><td>Hostages held 56 days.</td><td>Confirmed as commonly counted (<em>Fiji Times</em>). From 19 May to the release on 13 July 2000 is 55 days elapsed, 56 counting both end days.</td></tr>
<tr><td>Military took control; courts upheld the 1997 constitution; elections in 2001.</td><td>Confirmed. Bainimarama assumed executive authority 29 May 2000; High Court 15 November 2000; Court of Appeal 1 March 2001; elections 25 August–1 September 2001.</td></tr>
<tr><td>Clinton's foreword: "deft and diplomacy"; "what America stood for."</td><td>Quoted by IU news from the foreword. Jeff's copy of the book will allow a direct check.</td></tr>
<tr><td>The 2006 Ellison controversy.</td><td>Wikipedia on Siddique says his two-book swearing-in "was made into a point of contention" in 2006. Ellison's ceremonial oath on Jefferson's Qur'an was 4 January 2007.</td></tr>
<tr><td>2024 National Security Education Board.</td><td>Confirmed. Biden announced his intent to appoint him on 22 March 2024 (IU news).</td></tr>
<tr><td>Catherine is Catholic.</td><td>Not verified in the sources checked. The page says only that his wife, Catherine, brought a Bible.</td></tr>
</table>

<h2>Questions</h2>
<ol>
<li>Why are the Americans who chose the country so often among its most ardent patriots?</li>
<li>Siddique took his oath on two books. What does it say about a country when its officials can choose the book?</li>
<li>Three days before the coup he urged the prime minister to go slowly and respect the opposition. If you had been in his place, what would you have said?</li>
<li>Clinton wrote that Siddique showed Fijians "what America stood for." What do you think an ambassador shows, beyond what he says?</li>
<li>His father chose education over the family farm. What choice in your own family's story changed what came after?</li>
</ol>

<h2>Reading Notes: To Come</h2>
<p>Jeff is waiting for the book. His notes on <em>Leaps of Faith</em> and on President Clinton's foreword will be added to the web page once he has read them.</p>

<div class="sources">
<h2>Sources</h2>
<p>State Department press release, "M. Osman Siddique Sworn in as U.S. Ambassador to Fiji," 17 August 1999, via USIA: <a href="https://usinfo.org/usia/usinfo.state.gov/usa/islam/a081799.htm">usinfo.org</a>.</p>
<p>The White House, "President Clinton Names M. Osman Siddique for U.S. Ambassador," 28 May 1999: <a href="https://clintonwhitehouse6.archives.gov/1999/05/1999-05-28-siddique-named-us-ambassador-to-the-republic-of-fiji.html">clintonwhitehouse6.archives.gov</a>. "Official Delegation Accompanying the President to South Asia," 19 March 2000.</p>
<p>Office of the Historian, U.S. Department of State, <a href="https://history.state.gov/departmenthistory/people/siddique-m-osman">M. Osman Siddique</a>.</p>
<p><em>Public Papers of the Presidents: William J. Clinton, 2000</em>, news conference with Prime Minister Sheikh Hasina, Dhaka, 20 March 2000.</p>
<p>Indiana University Kelley School of Business news, "IU Kelley School alumnus and former U.S. ambassador to be appointed by President Biden to National Security Education Board," 2020, reshared 28 March 2024: <a href="https://news.iu.edu/kelley/live/news/53092-iu-kelley-school-alumnus-and-former-us-ambassador">news.iu.edu</a>.</p>
<p>M. Osman Siddique, <em>Leaps of Faith</em>, author's site with excerpts: <a href="https://www.osmansiddique.com/">osmansiddique.com</a>. Newswire release, 6 July 2020.</p>
<p>American Bazaar, "My nomination was a step forward toward acceptance, assimilation: Osman Siddique," 28 July 2021.</p>
<p>English Wikipedia, "M. Osman Siddique"; Banglapedia, "Ghani, M Osman"; English Wikipedia, "Osman Faruk."</p>
<p>English Wikipedia, "2000 Fijian coup d'état," its timeline, and "Republic of Fiji Islands v Prasad"; <em>Fiji Times</em>, "Chaudhry relives 2000 coup crisis" (56 days); IPU, Fiji elections 2001.</p>
<p>ABC <em>Four Corners</em>, "Cyclone George" (2000), transcript. Tehran Times / Reuters / AFP, "First Muslim U.S. Ambassador Sworn In," 19 August 1999.</p>
<p>Atlantic Council, expert page for M. Osman Siddique (East-West Center, 2011; Cabinet delegation). South Asians for America, biography.</p>
<p>Images: Wikimedia Commons, as credited under each picture.</p>
</div>
'''
BODY = BODY.replace("{{ }}", "")
def main():
    prep()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=doc("Ambassador M. Osman Siddique: Leaps of Faith, from Dhaka to Fiji", BODY), base_url=str(ROOT)).write_pdf(str(OUT))
    print(OUT, OUT.stat().st_size)
if __name__ == "__main__":
    main()
