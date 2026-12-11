"""Builds 'Important Timelines by Fawaz' PDF. Run: python3 make_timelines.py"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, NextPageTemplate)

NAVY = colors.HexColor("#1B2A4A")
SAFFRON = colors.HexColor("#E8892B")
GREEN = colors.HexColor("#2E7D4F")
LIGHT = colors.HexColor("#F4F1EA")

H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=20, textColor=NAVY, spaceAfter=4, leading=24)
SUB = ParagraphStyle("sub", fontName="Helvetica-Oblique", fontSize=10, textColor=colors.HexColor("#555555"), spaceAfter=8)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12.5, textColor=SAFFRON, spaceBefore=8, spaceAfter=4)
CELL = ParagraphStyle("cell", fontName="Helvetica", fontSize=9.5, leading=12.5)
DATE = ParagraphStyle("date", parent=CELL, fontName="Helvetica-Bold", textColor=NAVY)
HEAD = ParagraphStyle("head", parent=CELL, fontName="Helvetica-Bold", textColor=colors.white)
TOC = ParagraphStyle("toc", fontName="Helvetica", fontSize=21, leading=58, leftIndent=6 * mm)
TOC_H = ParagraphStyle("toch", parent=H1, fontSize=36, leading=42, spaceAfter=10)

# ---------------------------------------------------------------- data
# Each section: (title, subtitle, [(subheading or None, [(date, event), ...]), ...], header labels)
SECTIONS = []

SECTIONS.append(("Parliament", "Evolution and key moments of the Indian Parliament", [
    ("Before Independence", [
        ("1858", "Government of India Act: rule passes from the East India Company to the British Crown."),
        ("1861", "Indian Councils Act: Indians nominated to the Viceroy's legislative council."),
        ("1892", "Indian Councils Act: indirect elections introduced; members may discuss the budget."),
        ("1909", "Morley-Minto Reforms: separate electorates for Muslims."),
        ("1919", "Montagu-Chelmsford Reforms: bicameral central legislature; dyarchy in provinces."),
        ("12 Feb 1921", "Foundation stone of Parliament House (Sansad Bhavan) laid by the Duke of Connaught."),
        ("18 Jan 1927", "Parliament House (designed by Lutyens & Herbert Baker) inaugurated by Lord Irwin."),
        ("8 Apr 1929", "Bhagat Singh and B.K. Dutt throw bombs in the Central Legislative Assembly."),
        ("1935", "Government of India Act 1935: provincial autonomy, federal structure proposed."),
        ("14-15 Aug 1947", "Midnight session of the Constituent Assembly; Nehru's 'Tryst with Destiny' speech."),
    ]),
    ("After Independence", [
        ("1951-52", "First General Elections (25 Oct 1951 - 21 Feb 1952)."),
        ("3 Apr 1952", "Rajya Sabha (Council of States) first constituted."),
        ("17 Apr 1952", "First Lok Sabha constituted; first sitting on 13 May 1952."),
        ("15 May 1952", "G.V. Mavalankar elected first Speaker of Lok Sabha."),
        ("23 Aug 1954", "Hindi names 'Rajya Sabha' and 'Lok Sabha' adopted."),
        ("6 May 1961", "First joint sitting of Parliament (Dowry Prohibition Bill)."),
        ("1976", "Lok Sabha term extended during the Emergency (42nd Amendment)."),
        ("1989", "61st Amendment (1988) in force: voting age lowered from 21 to 18."),
        ("13 Dec 2001", "Terrorist attack on Parliament House."),
        ("3 Jun 2009", "Meira Kumar becomes first woman Speaker of Lok Sabha."),
        ("10 Dec 2020", "Foundation stone of the new Parliament building laid."),
        ("28 May 2023", "New Parliament building inaugurated; Sengol installed."),
        ("19 Sep 2023", "Proceedings shift to the new building; Women's Reservation Bill introduced (passed Sept 2023)."),
        ("24 Jun 2024", "First session of the 18th Lok Sabha; Om Birla re-elected Speaker on 26 Jun 2024."),
        ("Apr 2025", "Waqf (Amendment) Act passed by both Houses."),
        ("Sep 2025", "C.P. Radhakrishnan elected Vice-President (ex-officio Chairman of Rajya Sabha)."),
    ]),
]))

SECTIONS.append(("Revolutions", "World revolutions and India's agricultural & economic revolutions", [
    ("World Revolutions", [
        ("1688", "Glorious Revolution (England): constitutional monarchy established."),
        ("c.1760-1840", "Industrial Revolution begins in Britain."),
        ("1775-1783", "American Revolution; Declaration of Independence on 4 July 1776."),
        ("14 Jul 1789", "French Revolution - Storming of the Bastille ('Liberty, Equality, Fraternity')."),
        ("1791-1804", "Haitian Revolution: first successful slave revolt; Haiti independent."),
        ("1848", "'Springtime of Nations' - revolutions across Europe."),
        ("10 May 1857", "Revolt of 1857 begins at Meerut - India's First War of Independence."),
        ("1911", "Xinhai Revolution in China ends the Qing dynasty."),
        ("1917", "Russian Revolution (February & October/Bolshevik) under Lenin."),
        ("1 Oct 1949", "Chinese Communist Revolution: People's Republic of China proclaimed by Mao."),
        ("1959", "Cuban Revolution led by Fidel Castro."),
        ("1979", "Iranian (Islamic) Revolution."),
        ("1989", "Velvet Revolution (Czechoslovakia); fall of the Berlin Wall (9 Nov 1989)."),
        ("2010-2012", "Arab Spring across North Africa and the Middle East."),
    ]),
]))
COLOUR_REV = [
    ("Green", "Food grains", "M.S. Swaminathan (India), Norman Borlaug (world); began 1966-67"),
    ("White", "Milk (Operation Flood, 1970)", "Dr. Verghese Kurien"),
    ("Blue", "Fish / aquaculture", "Hiralal Chaudhuri & Arun Krishnan"),
    ("Yellow", "Oilseeds (1986)", "Sam Pitroda"),
    ("Golden", "Horticulture, honey (1991-2003)", "Nirpakh Tutej"),
    ("Silver", "Eggs / poultry", "Indira Gandhi"),
    ("Pink", "Onion, pharma, prawns", "Durgesh Patel"),
    ("Red", "Meat, tomato", "Vishal Tewari"),
    ("Grey", "Fertilisers", "-"),
    ("Black", "Petroleum / crude oil", "-"),
    ("Brown", "Leather, cocoa", "-"),
    ("Round", "Potato", "-"),
    ("Silver Fibre", "Cotton", "-"),
    ("Golden Fibre", "Jute", "-"),
    ("Evergreen", "Overall agricultural growth", "M.S. Swaminathan"),
]

SECTIONS.append(("Constitution", "Making and milestones of the Constitution of India", [
    ("Making of the Constitution", [
        ("1934", "M.N. Roy first proposes the idea of a Constituent Assembly."),
        ("1946", "Constituent Assembly formed under the Cabinet Mission Plan."),
        ("9 Dec 1946", "First meeting of the Constituent Assembly; Dr. Sachchidananda Sinha temporary President."),
        ("11 Dec 1946", "Dr. Rajendra Prasad elected permanent President; B.N. Rau Constitutional Adviser."),
        ("13 Dec 1946", "Nehru moves the Objectives Resolution (adopted 22 Jan 1947) - basis of the Preamble."),
        ("22 Jul 1947", "National Flag adopted."),
        ("29 Aug 1947", "Drafting Committee formed with Dr. B.R. Ambedkar as Chairman."),
        ("4 Nov 1948", "Draft Constitution introduced in the Assembly."),
        ("26 Nov 1949", "Constitution adopted (now Constitution Day / Samvidhan Divas)."),
        ("24 Jan 1950", "Members sign the Constitution; National Anthem & Song adopted; Rajendra Prasad elected President."),
        ("26 Jan 1950", "Constitution comes into force - India becomes a Republic."),
        ("Facts", "Took 2 years, 11 months, 18 days; 11 sessions; original: 395 Articles, 22 Parts, 8 Schedules."),
    ]),
    ("Key Amendments & Judgments", [
        ("1951", "1st Amendment: Ninth Schedule added."),
        ("1956", "7th Amendment: reorganisation of states on linguistic basis."),
        ("24 Apr 1973", "Kesavananda Bharati case: 'Basic Structure' doctrine."),
        ("1976", "42nd Amendment ('Mini Constitution'): Socialist, Secular, Integrity added; Fundamental Duties."),
        ("1978", "44th Amendment: Right to Property removed from Fundamental Rights."),
        ("1985", "52nd Amendment: Anti-Defection Law (Tenth Schedule)."),
        ("1992", "73rd & 74th Amendments: Panchayati Raj and Municipalities (in force 1993)."),
        ("2002", "86th Amendment: Right to Education - Article 21A."),
        ("2016", "101st Amendment: Goods and Services Tax (GST)."),
        ("2019", "103rd Amendment: 10% EWS reservation."),
        ("5 Aug 2019", "Article 370 provisions for Jammu & Kashmir abrogated."),
        ("2023", "106th Amendment: one-third reservation for women in Lok Sabha & State Assemblies."),
    ]),
]))

SECTIONS.append(("Sports & Games", "Milestones in Indian and world sport", [
    ("Olympics & World Events", [
        ("776 BCE", "First recorded ancient Olympic Games at Olympia, Greece."),
        ("1896", "First modern Olympics, Athens."),
        ("1900", "Norman Pritchard wins 2 silver medals for India at Paris."),
        ("1928", "India wins first Olympic hockey gold (Amsterdam) - Dhyan Chand."),
        ("1930", "First FIFA World Cup (Uruguay) and first Commonwealth Games (Hamilton, Canada)."),
        ("1951", "First Asian Games held in New Delhi."),
        ("1952", "K.D. Jadhav wins wrestling bronze - India's first individual Olympic medal."),
        ("1975", "India wins Men's Hockey World Cup; first Cricket World Cup held in England."),
        ("1980", "India's 8th and last Olympic hockey gold (Moscow)."),
        ("1982", "Asian Games hosted in New Delhi (9th Asiad)."),
        ("2000", "Karnam Malleswari - first Indian woman to win an Olympic medal (Sydney)."),
        ("2008", "Abhinav Bindra - India's first individual Olympic gold (Beijing, shooting)."),
        ("2010", "Commonwealth Games hosted in New Delhi."),
        ("2016", "Rio: P.V. Sindhu silver, Sakshi Malik bronze."),
        ("7 Aug 2021", "Neeraj Chopra wins javelin gold at Tokyo; India's best haul then (7 medals)."),
        ("2022", "India wins Thomas Cup (badminton) for the first time."),
        ("2023", "Asian Games Hangzhou: India's record 107 medals; Neeraj Chopra World Champion."),
        ("2024", "Paris Olympics: 6 medals; Manu Bhaker wins 2 medals at a single Games."),
        ("Sep 2024", "India wins both Open and Women's gold at the Chess Olympiad, Budapest."),
        ("12 Dec 2024", "D. Gukesh becomes youngest-ever World Chess Champion."),
        ("Jul 2025", "Divya Deshmukh wins FIDE Women's World Cup."),
        ("2030 (upcoming)", "Ahmedabad selected to host the 2030 Commonwealth Games."),
    ]),
    ("Cricket", [
        ("25 Jun 1932", "India plays its first Test match at Lord's."),
        ("25 Jun 1983", "India wins first Cricket World Cup under Kapil Dev."),
        ("2007", "India wins inaugural T20 World Cup under M.S. Dhoni."),
        ("2 Apr 2011", "India wins ODI World Cup at Mumbai."),
        ("2013", "India wins ICC Champions Trophy."),
        ("29 Jun 2024", "India wins T20 World Cup (Barbados) under Rohit Sharma."),
        ("9 Mar 2025", "India wins ICC Champions Trophy 2025."),
        ("2 Nov 2025", "India women win their first ODI World Cup under Harmanpreet Kaur."),
    ]),
]))

SECTIONS.append(("Movements", "Indian freedom struggle and social/environmental movements", [
    ("Freedom Struggle", [
        ("28 Dec 1885", "Indian National Congress founded (A.O. Hume; first President W.C. Bonnerjee)."),
        ("7 Aug 1905", "Swadeshi Movement launched against the Partition of Bengal."),
        ("1906", "All-India Muslim League founded at Dhaka."),
        ("1907", "Surat Split of Congress (Moderates vs Extremists)."),
        ("9 Jan 1915", "Gandhi returns to India from South Africa."),
        ("1916", "Home Rule Leagues (Tilak & Annie Besant); Lucknow Pact."),
        ("1917", "Champaran Satyagraha - Gandhi's first in India."),
        ("1918", "Kheda Satyagraha and Ahmedabad Mill Strike."),
        ("13 Apr 1919", "Jallianwala Bagh massacre (after Rowlatt Act protests)."),
        ("1919-1924", "Khilafat Movement."),
        ("1 Aug 1920", "Non-Cooperation Movement launched."),
        ("5 Feb 1922", "Chauri Chaura incident; Non-Cooperation withdrawn."),
        ("1928", "Simon Commission boycott; Bardoli Satyagraha (Sardar Patel)."),
        ("Dec 1929", "Lahore Session: Purna Swaraj resolution; 26 Jan 1930 celebrated as Independence Day."),
        ("12 Mar - 6 Apr 1930", "Dandi March: Civil Disobedience Movement begins."),
        ("1931", "Gandhi-Irwin Pact; Second Round Table Conference."),
        ("1932", "Poona Pact (Gandhi & Ambedkar)."),
        ("8 Aug 1942", "Quit India Movement ('Do or Die')."),
        ("1946", "Royal Indian Navy Mutiny; Cabinet Mission."),
        ("15 Aug 1947", "India attains Independence."),
    ]),
    ("Other Movements", [
        ("18 Apr 1951", "Bhoodan Movement - Vinoba Bhave, Pochampally (Telangana)."),
        ("1955-1968", "US Civil Rights Movement; March on Washington 1963 (M.L. King Jr.)."),
        ("1973", "Chipko Movement (Uttarakhand) - Sunderlal Bahuguna, Gaura Devi."),
        ("1974", "J.P. Movement / 'Total Revolution' - Jayaprakash Narayan."),
        ("1983", "Appiko Movement (Karnataka)."),
        ("1985", "Narmada Bachao Andolan - Medha Patkar."),
        ("1994", "End of apartheid; Nelson Mandela elected President of South Africa."),
        ("2011", "India Against Corruption (Anna Hazare) - Jan Lokpal demand."),
    ]),
]))

SECTIONS.append(("History", "Key dates from ancient to modern India and the world", [
    ("Indian History", [
        ("c.3300-1300 BCE", "Indus Valley (Harappan) Civilisation."),
        ("c.1500-500 BCE", "Vedic Period."),
        ("6th c. BCE", "Gautama Buddha and Mahavira; rise of the 16 Mahajanapadas."),
        ("326 BCE", "Alexander invades; Battle of the Hydaspes against Porus."),
        ("c.321 BCE", "Chandragupta Maurya founds the Maurya Empire."),
        ("c.261 BCE", "Kalinga War; Ashoka embraces Buddhism."),
        ("c.320 CE", "Gupta Empire founded - 'Golden Age'."),
        ("1191 / 1192", "First and Second Battles of Tarain (Prithviraj Chauhan vs Muhammad Ghori)."),
        ("1206", "Delhi Sultanate founded by Qutb-ud-din Aibak."),
        ("1336", "Vijayanagara Empire founded by Harihara and Bukka."),
        ("20 May 1498", "Vasco da Gama reaches Calicut."),
        ("1526", "First Battle of Panipat: Babur founds the Mughal Empire."),
        ("1556", "Second Battle of Panipat: Akbar defeats Hemu."),
        ("1576", "Battle of Haldighati (Maharana Pratap vs Akbar's army)."),
        ("31 Dec 1600", "East India Company receives its charter."),
        ("1674", "Coronation of Chhatrapati Shivaji Maharaj."),
        ("23 Jun 1757", "Battle of Plassey."),
        ("1761", "Third Battle of Panipat."),
        ("1764", "Battle of Buxar."),
        ("1857", "Revolt of 1857; Crown rule from 1858."),
        ("1911", "Capital shifted from Calcutta to Delhi (announced at Delhi Durbar)."),
        ("15 Aug 1947", "Independence and Partition."),
        ("30 Jan 1948", "Mahatma Gandhi assassinated."),
        ("1962 / 1965 / 1971", "Wars: India-China; India-Pakistan; 1971 war and creation of Bangladesh."),
        ("18 May 1974", "Pokhran-I nuclear test ('Smiling Buddha')."),
        ("11 & 13 May 1998", "Pokhran-II nuclear tests."),
        ("1991", "Economic liberalisation (LPG reforms)."),
        ("1999", "Kargil War (victory on 26 July)."),
        ("23 Aug 2023", "Chandrayaan-3 lands near the Moon's south pole."),
    ]),
    ("World History", [
        ("1914-1918", "First World War."),
        ("1939-1945", "Second World War."),
        ("24 Oct 1945", "United Nations founded."),
        ("20 Jul 1969", "Apollo 11: first humans on the Moon."),
        ("9 Nov 1989", "Fall of the Berlin Wall."),
        ("26 Dec 1991", "Dissolution of the Soviet Union."),
    ]),
]))

SECTIONS.append(("Government", "Key milestones in the Government of India", [
    (None, [
        ("15 Aug 1947", "Jawaharlal Nehru becomes first Prime Minister; Lord Mountbatten Governor-General."),
        ("21 Jun 1948", "C. Rajagopalachari becomes the first and only Indian Governor-General."),
        ("25 Jan 1950", "Election Commission of India established (National Voters' Day)."),
        ("26 Jan 1950", "Dr. Rajendra Prasad becomes first President; Supreme Court inaugurated 28 Jan 1950."),
        ("15 Mar 1950", "Planning Commission set up; First Five-Year Plan from 1951."),
        ("1 Nov 1956", "States Reorganisation Act comes into effect."),
        ("1964 / 1966", "Lal Bahadur Shastri PM; Indira Gandhi becomes first woman PM (1966)."),
        ("25 Jun 1975", "National Emergency declared (till 21 Mar 1977)."),
        ("1977", "Morarji Desai heads first non-Congress government."),
        ("1984-1991", "Rajiv Gandhi; V.P. Singh; Chandra Shekhar as Prime Ministers."),
        ("1991-1996", "P.V. Narasimha Rao: economic reforms with Dr. Manmohan Singh as Finance Minister."),
        ("1998-2004", "Atal Bihari Vajpayee government."),
        ("2004-2014", "Dr. Manmohan Singh, Prime Minister (UPA)."),
        ("25 Jul 2007", "Pratibha Patil becomes first woman President."),
        ("2 Jun 2014", "Telangana becomes India's 29th state."),
        ("26 May 2014", "Narendra Modi sworn in as Prime Minister."),
        ("1 Jan 2015", "NITI Aayog replaces the Planning Commission."),
        ("8 Nov 2016", "Demonetisation of Rs 500 and Rs 1000 notes."),
        ("1 Jul 2017", "Goods and Services Tax (GST) rolled out."),
        ("31 Oct 2019", "J&K and Ladakh become Union Territories."),
        ("25 Jul 2022", "Droupadi Murmu sworn in as 15th President."),
        ("1 Jul 2024", "New criminal laws (BNS, BNSS, BSA) replace IPC, CrPC & Evidence Act."),
        ("9 Jun 2024", "Narendra Modi sworn in for a third consecutive term."),
        ("12 Sep 2025", "C.P. Radhakrishnan sworn in as 15th Vice-President."),
        ("24 Nov 2025", "Justice Surya Kant sworn in as 53rd Chief Justice of India."),
    ]),
]))

SECTIONS.append(("Rights & Bills", "Landmark rights charters, Acts and judgments", [
    ("International", [
        ("1215", "Magna Carta (England)."),
        ("1689", "English Bill of Rights."),
        ("1789", "Declaration of the Rights of Man and of the Citizen (France)."),
        ("1791", "US Bill of Rights (first 10 amendments)."),
        ("10 Dec 1948", "Universal Declaration of Human Rights adopted by the UN."),
        ("1966", "ICCPR and ICESCR (International Covenants) adopted."),
        ("1979", "CEDAW - convention on women's rights."),
        ("1989", "UN Convention on the Rights of the Child."),
    ]),
    ("India", [
        ("1829", "Abolition of Sati (Lord William Bentinck; Raja Ram Mohan Roy)."),
        ("1856", "Hindu Widows' Remarriage Act (Ishwar Chandra Vidyasagar)."),
        ("1929", "Child Marriage Restraint Act (Sarda Act)."),
        ("1955", "Untouchability (Offences) Act; renamed Protection of Civil Rights Act 1976."),
        ("1955-56", "Hindu Code Bills (Marriage, Succession, Adoption)."),
        ("1961", "Dowry Prohibition Act."),
        ("1986", "Consumer Protection Act (24 Dec); new Act in 2019."),
        ("1989", "SC/ST (Prevention of Atrocities) Act."),
        ("1993", "Protection of Human Rights Act; NHRC set up (12 Oct 1993)."),
        ("2005", "Right to Information Act (in force 12 Oct 2005); MGNREGA; Domestic Violence Act."),
        ("2009", "Right to Education Act (in force 1 Apr 2010)."),
        ("2012", "POCSO Act (protection of children)."),
        ("2013", "National Food Security Act; Lokpal and Lokayuktas Act."),
        ("2016", "Rights of Persons with Disabilities Act."),
        ("24 Aug 2017", "Right to Privacy declared a Fundamental Right (Puttaswamy case)."),
        ("6 Sep 2018", "Section 377 decriminalised (Navtej Singh Johar case)."),
        ("2019", "Muslim Women (Triple Talaq) Act; Transgender Persons Act; Citizenship (Amendment) Act."),
        ("2020-2021", "Three farm laws passed (2020) and repealed (Nov 2021)."),
        ("2023", "Digital Personal Data Protection Act; Nari Shakti Vandan Adhiniyam (women's reservation)."),
        ("2025", "Waqf (Amendment) Act."),
    ]),
]))

INDIA_DAYS = [
    ("9 Jan", "Pravasi Bharatiya Divas"), ("12 Jan", "National Youth Day (Swami Vivekananda)"),
    ("15 Jan", "Indian Army Day"), ("23 Jan", "Parakram Diwas (Netaji Subhas Chandra Bose)"),
    ("24 Jan", "National Girl Child Day"), ("25 Jan", "National Voters' Day; National Tourism Day"),
    ("26 Jan", "Republic Day"), ("30 Jan", "Martyrs' Day (Shaheed Diwas)"),
    ("28 Feb", "National Science Day (Raman Effect)"), ("4 Mar", "National Safety Day"),
    ("16 Mar", "National Vaccination Day"), ("5 Apr", "National Maritime Day"),
    ("11 Apr", "National Safe Motherhood Day"), ("14 Apr", "Ambedkar Jayanti"),
    ("21 Apr", "Civil Services Day"), ("24 Apr", "National Panchayati Raj Day"),
    ("11 May", "National Technology Day"), ("21 May", "Anti-Terrorism Day"),
    ("25 Jun", "Samvidhan Hatya Diwas"), ("29 Jun", "National Statistics Day"),
    ("1 Jul", "National Doctors' Day (Dr. B.C. Roy); CA Day"), ("26 Jul", "Kargil Vijay Diwas"),
    ("7 Aug", "National Handloom Day"), ("14 Aug", "Partition Horrors Remembrance Day"),
    ("15 Aug", "Independence Day"), ("20 Aug", "Sadbhavana Diwas"),
    ("23 Aug", "National Space Day"), ("29 Aug", "National Sports Day (Major Dhyan Chand)"),
    ("5 Sep", "Teachers' Day (Dr. S. Radhakrishnan)"), ("14 Sep", "Hindi Diwas"),
    ("15 Sep", "Engineers' Day (M. Visvesvaraya)"), ("2 Oct", "Gandhi Jayanti"),
    ("8 Oct", "Indian Air Force Day"), ("31 Oct", "Rashtriya Ekta Diwas (Sardar Patel)"),
    ("11 Nov", "National Education Day (Maulana Azad)"), ("14 Nov", "Children's Day (Nehru)"),
    ("15 Nov", "Janjatiya Gaurav Divas (Birsa Munda)"), ("26 Nov", "Constitution Day (Samvidhan Divas)"),
    ("4 Dec", "Indian Navy Day"), ("7 Dec", "Armed Forces Flag Day"),
    ("14 Dec", "National Energy Conservation Day"), ("16 Dec", "Vijay Diwas (1971 war)"),
    ("22 Dec", "National Mathematics Day (Ramanujan)"), ("23 Dec", "Kisan Diwas (Chaudhary Charan Singh)"),
    ("24 Dec", "National Consumer Day"), ("25 Dec", "Good Governance Day (Atal Bihari Vajpayee)"),
    ("26 Dec", "Veer Baal Diwas"),
]

INTL_DAYS = [
    ("4 Jan", "World Braille Day"), ("10 Jan", "World Hindi Day"),
    ("24 Jan", "International Day of Education"), ("27 Jan", "International Holocaust Remembrance Day"),
    ("2 Feb", "World Wetlands Day"), ("4 Feb", "World Cancer Day"),
    ("13 Feb", "World Radio Day"), ("20 Feb", "World Day of Social Justice"),
    ("21 Feb", "International Mother Language Day"), ("8 Mar", "International Women's Day"),
    ("15 Mar", "World Consumer Rights Day"), ("20 Mar", "International Day of Happiness"),
    ("21 Mar", "International Day of Forests"), ("22 Mar", "World Water Day"),
    ("23 Mar", "World Meteorological Day"), ("24 Mar", "World Tuberculosis Day"),
    ("7 Apr", "World Health Day"), ("18 Apr", "World Heritage Day"),
    ("22 Apr", "Earth Day"), ("23 Apr", "World Book & Copyright Day"),
    ("1 May", "International Labour Day"), ("3 May", "World Press Freedom Day"),
    ("8 May", "World Red Cross Day"), ("15 May", "International Day of Families"),
    ("17 May", "World Telecommunication Day"), ("22 May", "International Day for Biological Diversity"),
    ("31 May", "World No Tobacco Day"), ("5 Jun", "World Environment Day"),
    ("8 Jun", "World Oceans Day"), ("12 Jun", "World Day Against Child Labour"),
    ("14 Jun", "World Blood Donor Day"), ("21 Jun", "International Day of Yoga"),
    ("26 Jun", "International Day Against Drug Abuse"), ("11 Jul", "World Population Day"),
    ("15 Jul", "World Youth Skills Day"), ("18 Jul", "Nelson Mandela International Day"),
    ("28 Jul", "World Hepatitis Day"), ("29 Jul", "International Tiger Day"),
    ("9 Aug", "International Day of the World's Indigenous Peoples"), ("12 Aug", "International Youth Day"),
    ("19 Aug", "World Humanitarian Day; World Photography Day"), ("8 Sep", "International Literacy Day"),
    ("15 Sep", "International Day of Democracy"), ("16 Sep", "World Ozone Day"),
    ("21 Sep", "International Day of Peace"), ("27 Sep", "World Tourism Day"),
    ("1 Oct", "International Day of Older Persons"), ("2 Oct", "International Day of Non-Violence"),
    ("5 Oct", "World Teachers' Day"), ("10 Oct", "World Mental Health Day"),
    ("11 Oct", "International Day of the Girl Child"), ("16 Oct", "World Food Day"),
    ("24 Oct", "United Nations Day"), ("14 Nov", "World Diabetes Day"),
    ("16 Nov", "International Day for Tolerance"), ("19 Nov", "World Toilet Day; International Men's Day"),
    ("20 Nov", "World Children's Day"), ("25 Nov", "Intl. Day for Elimination of Violence against Women"),
    ("1 Dec", "World AIDS Day"), ("3 Dec", "International Day of Persons with Disabilities"),
    ("9 Dec", "International Anti-Corruption Day"), ("10 Dec", "Human Rights Day"),
    ("11 Dec", "International Mountain Day"), ("18 Dec", "International Migrants Day"),
]


# ---------------------------------------------------------------- rendering
def table(rows, widths, header):
    data = [[Paragraph(h, HEAD) for h in header]]
    for r in rows:
        data.append([Paragraph(r[0], DATE)] + [Paragraph(c, CELL) for c in r[1:]])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.25, colors.HexColor("#D8D2C4")),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def cover(c, doc):
    w, h = A4
    c.saveState()
    c.setFillColor(NAVY); c.rect(0, 0, w, h, fill=1, stroke=0)
    c.setFillColor(SAFFRON); c.rect(0, h - 22 * mm, w, 8 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white); c.rect(0, h - 30 * mm, w, 8 * mm, fill=1, stroke=0)
    c.setFillColor(GREEN); c.rect(0, h - 38 * mm, w, 8 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 46); c.drawCentredString(w / 2, h * 0.60, "IMPORTANT")
    c.drawCentredString(w / 2, h * 0.60 - 54, "TIMELINES")
    c.setStrokeColor(SAFFRON); c.setLineWidth(2)
    c.line(w / 2 - 60 * mm, h * 0.60 - 80, w / 2 + 60 * mm, h * 0.60 - 80)
    c.setFont("Helvetica-Oblique", 22); c.setFillColor(SAFFRON)
    c.drawCentredString(w / 2, h * 0.60 - 115, "by Fawaz")
    c.setFillColor(colors.HexColor("#C9D3E6")); c.setFont("Helvetica", 11)
    lines = ["Parliament  |  Revolutions  |  Constitution  |  Sports & Games  |  Movements",
             "History  |  Government  |  Rights & Bills",
             "Important Days of India  |  Important International Days"]
    for i, l in enumerate(lines):
        c.drawCentredString(w / 2, h * 0.30 - i * 18, l)
    c.setFont("Helvetica", 9); c.drawCentredString(w / 2, 20 * mm, "A quick-revision guide for General Knowledge & competitive exams")
    c.restoreState()


def page(c, doc):
    w, h = A4
    c.saveState()
    c.setFillColor(SAFFRON); c.rect(0, h - 6 * mm, w, 6 * mm, fill=1, stroke=0)
    c.setFont("Helvetica", 8); c.setFillColor(colors.grey)
    c.drawString(18 * mm, 10 * mm, "Important Timelines by Fawaz")
    c.drawRightString(w - 18 * mm, 10 * mm, f"Page {doc.page}")
    c.restoreState()


def build(path):
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                          topMargin=18 * mm, bottomMargin=18 * mm,
                          title="Important Timelines by Fawaz", author="Fawaz")
    fr = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
    doc.addPageTemplates([PageTemplate("cover", [fr], onPage=cover),
                          PageTemplate("body", [fr], onPage=page)])
    W = doc.width
    s = [NextPageTemplate("body"), PageBreak()]

    names = [x[0] for x in SECTIONS] + ["Important Days of India", "Important International Days"]
    s += [Spacer(1, 10), Paragraph("Contents", TOC_H), Spacer(1, 16)]
    for i, n in enumerate(names, 1):
        s.append(Paragraph(f"<font color='#E8892B'><b>{i:02d}</b></font>&nbsp;&nbsp;&nbsp;&nbsp;{n}", TOC))
    s.append(PageBreak())

    two = [32 * mm, W - 32 * mm]
    for i, (title, sub, groups) in enumerate(SECTIONS, 1):
        s += [Paragraph(f"{i}. {title}", H1), Paragraph(sub, SUB)]
        for gname, rows in groups:
            if gname:
                s.append(Paragraph(gname, H2))
            s.append(table(rows, two, ["Year / Date", "Event"]))
        if title == "Revolutions":
            s.append(Paragraph("India's Colour Revolutions", H2))
            s.append(table(COLOUR_REV, [28 * mm, 55 * mm, W - 83 * mm], ["Revolution", "Related to", "Associated person / period"]))
        s.append(PageBreak())

    s += [Paragraph("9. Important Days of India", H1), Paragraph("National days observed across the year", SUB),
          table(INDIA_DAYS, two, ["Date", "Day"]), PageBreak()]
    s += [Paragraph("10. Important International Days", H1), Paragraph("Days observed worldwide (mostly UN-recognised)", SUB),
          table(INTL_DAYS, two, ["Date", "Day"])]
    doc.build(s)


if __name__ == "__main__":
    build("Important_Timelines_by_Fawaz.pdf")
