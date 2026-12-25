"""Generator for the Yoo Lab static site. Writes plain HTML pages with a shared header/footer.
This script is a convenience for building; the site itself is the HTML/CSS output."""
import pathlib, re

OUT = pathlib.Path(__file__).resolve().parent  # pages are written next to this script
LAB = "Yoo Lab"
EMAIL = "daniel.yoo@ttu.edu"
PHONE = "806.834.4184"
SCHOLAR = "https://scholar.google.com/citations?user=VEdPuPUAAAAJ"
LINKEDIN = "https://www.linkedin.com/in/danielyyoo/"
DEPT = "https://www.depts.ttu.edu/che/"
UPDATED = "December 24, 2026"  # change this date whenever you update the site
SEARCH = ("The Yoo Lab website, a university research group in chemical engineering at Texas Tech University. "
          "Visitors read about engineering programmable microbes for food, health and sustainability, meet lab members, "
          "browse publications and find PhD and undergraduate openings. Navy and scarlet academic lab homepage with research figures.")

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="claude:search" content="{search}">
  <meta name="description" content="{desc}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:wght@600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/style.css">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='20' fill='%23cc0000'/><text x='50' y='70' font-size='60' text-anchor='middle' fill='white' font-family='Georgia' font-weight='bold'>Y</text></svg>">
  <script src="assets/main.js" defer></script>
</head>
<body>
<header class="site-header">
  <div class="container nav">
    <a class="brand" href="index.html"><svg class="logo-mark" viewBox="14 28 172 160" width="48" height="45" aria-hidden="true"><rect x="100" y="84" width="82" height="32" rx="16" fill="#cc0000" transform="rotate(210 100 100)"/><rect x="100" y="84" width="82" height="32" rx="16" fill="#0e8c86" transform="rotate(330 100 100)"/><rect x="100" y="84" width="82" height="32" rx="16" fill="#1d2b57" transform="rotate(90 100 100)"/><circle cx="100" cy="100" r="16" fill="#cc0000"/><circle cx="100" cy="100" r="6" fill="#ffffff"/></svg><span><strong>The {lab}</strong></span></a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false">&#9776;</button>
    <ul class="nav-links">
      <li><a href="index.html">Home</a></li>
      <li class="has-sub"><a href="research.html">Research <span class="caret">&#9662;</span></a>
        <ul class="sub">
          <li><a href="research-commensal.html">Commensal bioengineering</a></li>
          <li><a href="research-biomanufacturing.html">Living biomanufactories</a></li>
          <li><a href="research-peptide-evolution.html">Peptide evolution</a></li>
        </ul>
      </li>
      <li><a href="people.html">People</a></li>
      <li><a href="publications.html">Publications</a></li>
      <li><a href="news.html">News</a></li>
      <li class="has-sub"><span class="nav-label" tabindex="0">Contact <span class="caret">&#9662;</span></span>
        <ul class="sub">
          <li><a href="join.html">Join Us</a></li>
          <li><a href="bse.html">Biological Systems Engineering (BSE)</a></li>
        </ul>
      </li>
    </ul>
  </div>
</header>
<main>
"""

FOOT = f"""</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <h4>The {LAB}</h4>
        Livermore Center, Room 102<br>
        Department of Chemical Engineering<br>
        Edward E. Whitacre Jr. College of Engineering<br>
        Texas Tech University<br>
        Lubbock, TX 79409
      </div>
      <div class="resources">
        <h4>Resources</h4>
        <span class="sub-h">Undergraduate</span>
        <a href="https://www.depts.ttu.edu/scholarships/">TTU Scholarships</a><br>
        <a href="https://www.depts.ttu.edu/true/scholars">TrUE Scholars (undergraduate research)</a><br>
        <a href="https://www.depts.ttu.edu/ciser/student-research/urs-program">CISER Research Scholars</a><br>
        <span class="sub-h">Graduate</span>
        <a href="https://www.depts.ttu.edu/gradschool/financial-support/GeneralFellowships.php">Graduate School Fellowships</a><br>
        <a href="https://www.depts.ttu.edu/gradschool/financial-support/external-fellowships.php">External Fellowships &amp; Grants</a>
      </div>
      <div>
        <h4>Links</h4>
        <a href="join.html">Join the lab</a><br>
        <a href="{DEPT}">TTU Chemical Engineering</a>
        <span class="sub-h">Core facilities</span>
        <a href="https://www.depts.ttu.edu/biotechnologyandgenomics/corelabfacility/">Genomics &amp; Proteomics</a><br>
        <a href="https://www.depts.ttu.edu/research/facilities/iLSF/">Integrated Life Sciences Facility</a><br>
        <a href="https://ttuhsc.edu/research/divisions/imaging-core-lubbock.aspx">TTUHSC Core Facilities</a><br>
        <a href="https://www.depts.ttu.edu/research/researchers/core-facilities.php">All TTU core facilities</a>
      </div>
      <div class="footer-logo"><a href="https://www.ttu.edu/"><img src="assets/img/ttu-logo-dark.png" alt="Texas Tech University"></a></div>
    </div>
    <div class="fine">&copy; <span id="year"></span> The {LAB}, Texas Tech University. <span class="updated">Last updated: {UPDATED}</span></div>
  </div>
</footer>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "ce84bc5b110c4452a2bdb70d21088efa"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""

def page(name, title, desc, body):
    (OUT / name).write_text(HEAD.format(title=title, desc=desc, lab=LAB, search=SEARCH) + body + FOOT)

ME = '<span class="me">{}</span>'

# ------------------------------------------------------------------ data
DIRECTIONS = [
    dict(id="commensal", extra=[("fig-sepi-engineering.jpg", "Engineered Staphylococcus epidermidis with a recombinant operon breaking down skin fatty acids or producing terpenes from skin nutrients", "Engineered <em>Staphylococcus epidermidis</em> carrying a recombinant operon in its genome can break down skin chemicals such as fatty acids, or turn skin sugars, amino acids and micronutrients into new products such as terpenes, with applications in odor, mosquito deterrence and pathogen inhibition.")],  short="Commensal bioengineering", tile="tile-commensal.jpg",
         title="Commensal bioengineering for therapeutic and environmental applications",
         img=None, alt="Commensal bioengineering: personalized microbial consortia, real-time bioreporting, decoding the microbiome language and programmable commensal platforms",
         teaser="Engineering native human-associated microorganisms to sense, produce, and transform molecules within complex biological environments.",
         intro="The gut microbiome has been studied intensively, but the native flora of the skin, oral cavity, mucosa and lungs remain largely untapped. These bacteria are already adapted to live on us, which makes them ideal platforms for localized molecule production, sensing and therapy, if we can learn to engineer them.",
         bullets=["Engineer human commensals to biosynthesize and degrade molecules on the host, building on our work making <em>S. epidermidis</em> produce terpenes and break down skin fatty acids",
                  "Transfer genetic payloads into multiple native skin isolates at once to assemble synthetic, multi-species skin communities",
                  "Build living biosensors that report on host and environmental cues without disrupting the skin",
                  "Benchmark persistence, genetic stability and function in reconstructed human skin models"],
         question="What interactions dominate the interface between host, microbe and environment, and can commensal microbiomes be programmed to help their hosts?",
         caption="Commensal bioengineering: personalized microbial consortia, real-time bioreporting, decoding the microbiome language, and programmable commensal platforms."),
    dict(id="food", banner="banner-food.jpg", featured=dict(title="Featured work: plastic waste to protein and vitamins", img="fig-plastic-to-food.png", alt="Plastic waste converted by a chemical process and then a biological process into microbial-based food", text="A hybrid chemical-biological process converts post-consumer polyethylene into dicarboxylic acids that serve as carbon feedstocks for engineered <em>Acinetobacter baylyi</em>. The bacteria transform plastic-derived carbon into protein-rich biomass and produce the micronutrients riboflavin or &beta;-carotene, demonstrating a potential route for converting plastic waste into nutritious food ingredients.", cite="Yoo <em>et al.</em>, <em>Nature Chemical Engineering</em>, 2026", photo="photo-plastic-to-food.jpg", photo_caption="From polyethylene to food: HDPE/LDPE plastic, the mixed dicarboxylic acids (DCAs) made from it, and a prototype food bar."), short="Living biomanufactories", tile="tile-food.jpg",
         title="Living biomanufactories for resilient food systems",
         img=None,
         alt="Living biomanufactories: diversification of feedstocks, programmable nutrition, expanding edible microorganisms and synthetic cells as microbial food",
         teaser="Turning waste, CO&#8322; and other unconventional feedstocks into protein, vitamins and food with edible microbes.",
         intro="Microbes can be both the factory and the food. We engineer edible, food-compatible microorganisms that convert unconventional or waste-derived carbon into nutritious biomass, building on our hybrid chemical-biological process that turns polyethylene waste into protein- and vitamin-rich bacteria.",
         bullets=["Engineer edible and GRAS microorganisms as both production chassis and final food products",
                  "Convert plastic waste, CO&#8322;-derived chemicals and other unconventional feedstocks into protein, vitamins and other nutrients",
                  "Develop minimal and chimeric synthetic-cell platforms with programmable substrate use, metabolism and nutritional output",
                  "Integrate strain engineering with bioprocess design, sustainability analysis and scale-up"],
         question="Can we design microbial food systems that run on waste and renewable carbon, anywhere they are needed?",
         caption="Living biomanufactories: diversification of feedstocks, programmable nutrition, expanding edible microorganisms, and synthetic cells as microbial food.",
         caption2="Coupling electrochemical CO&#8322; conversion with fungal fermentation to make protein-rich food biomass."),
    dict(id="peptides", featured_first=True, featured=dict(title="Featured work: a Sos proteomimetic as a pan-Ras inhibitor", img="fig-sos-proteomimetic.png", alt="H-Ras bound by the Sos &alpha;H and &alpha;I helices, with helical wheels of the native sequence and the optimized crosslinked helix dimer CHD-5", text="Ras proteins are activated by Sos, which engages Ras through two helices, &alpha;H and &alpha;I. We mimicked this two-helix interface with a crosslinked helix dimer: native hotspot residues were kept, others modified, aliphatic residues optimized, and the two helices tied together by a covalent crosslinker. The resulting proteomimetic, CHD-5, binds wild-type and oncogenic Ras, enters cells by macropinocytosis and suppresses Ras&ndash;ERK signaling in Ras-mutant cancer cells.", cite="Yoo <em>et al.</em>, <em>Proc Natl Acad Sci USA</em>, 2021"), short="Peptide evolution", tile="tile-peptides.jpg",
         title="Peptide evolution for targeted therapeutics and programmable microbiomes",
         img="fig-peptides.png", alt="Peptide engineering: one cell one library, evolving bioactive peptides, personalized microbial consortia",
         teaser="Continuous evolution of modified peptides that steer microbial communities and target disease.",
         intro="Peptides combine the specificity of proteins with the size of drugs. Drawing on our background in peptidomimetic chemistry, we are building RivolvR, a platform that couples continuous, targeted diversification of ribosomally synthesized peptides (RiPPs) with functional screening inside living cells.",
         bullets=["Generate &ldquo;one cell, one library&rdquo; peptide diversity with continuous in-cell evolution",
                  "Discover narrow-spectrum antimicrobials and signaling peptides, for example against <em>S. aureus</em> while sparing beneficial commensals such as <em>S. epidermidis</em>",
                  "Separate peptide signaling from growth inhibition to rewire quorum sensing and biofilm behavior",
                  "Deploy peptide-producing strains in defined, personalized microbial consortia"],
         question="Can evolved peptides control who lives in a microbial community, and how they behave?",
         caption="Peptide engineering: microbial engineering, modified peptides and continuous evolution."),
]

FOUNDATIONS = [
    dict(where="Postdoc · MIT, Voigt Lab", title="Plastic waste to protein and vitamins",
         text="A two-step chemical-biological process breaks polyethylene into dicarboxylic acids, which an engineered <em>Acinetobacter baylyi</em> grows on to make protein-rich biomass with riboflavin or &beta;-carotene.",
         stats=[("67%", "of plastic converted to acids (wt)"), ("9 / 9", "essential amino acids in biomass")]),
    dict(where="Postdoc · MIT, Voigt Lab", title="Re-engineering human skin bacteria",
         text="We installed a 7-gene pathway that lets <em>Staphylococcus epidermidis</em> make eight volatile terpenes, and a 5-gene pathway to degrade skin fatty acids, in strains that persist in skin communities.",
         stats=[("8", "terpenes produced"), ("C3&ndash;C20", "fatty acids degraded")]),
    dict(where="Ph.D. · NYU, Arora Lab", title="Peptidomimetics against &ldquo;undruggable&rdquo; Ras",
         text="Designed protein mimics that bind Ras, including a covalent inhibitor of oncogenic Ras G12C, and showed that macropinocytosis drives peptide uptake into Ras-mutant cancer cells.",
         stats=[("3", "first-author papers (PNAS, JACS, ACS Chem Bio)")]),
]

# ---- Commentaries & perspectives (Spotlights, News & Views, Perspectives...): newest first,
# numbered separately with keys "C1", "C2", ... Shown in their own section on the Publications page.
COMMENTARIES = [
    ("C1", 'Designing electrocatalysis for microbial food production',
     f'{ME.format("Yoo, D.Y.")}',
     '<em>Trends in Biotechnology</em>, 2027', 'In press'),
]

PUBS = [
    (19, 'Engineering the human skin bacterium <em>Staphylococcus epidermidis</em> to make or degrade chemicals',
     f'{ME.format("Yoo, D.Y.")}, Hassan, M.I., Nguyen, T.D., Schneider, J.J., Maloney, A.L., Vedula, E.M., Merriman, J.A., Yang, D.F., Akbari, O.S., Fischbach, M.A., Voigt, C.A.',
     '<em>Nature Communications</em>, 2026', 'Under revision'),
    (18, 'Polyethylene waste conversion to protein and vitamins using a chemical-biological process',
     f'{ME.format("Yoo, D.Y.")}, de Winter, T.M., Hassan, M.I., Stukenbroeker, T.S., Nattermann, U., Wang, A.Z., Yadav, S., Vientos-Robles, Y., Ho, J., Higginson, C.J., Yu, O., Le Roy, J.J., Voigt, C.A.',
     '<em>Nature Chemical Engineering</em>, 2026', ''),
    (17, 'A Sos proteomimetic as a pan-Ras inhibitor',
     f'{ME.format("Yoo, D.Y.")}*, Hong, S.H.*, Conway, L., Richards-Corke, K.C., Parker, C.G., Arora, P.S.',
     '<em>Proc Natl Acad Sci USA</em>, 2021, 118(18), 1&ndash;11', '*Co-first author'),
    (16, 'Macropinocytosis as a key determinant of peptidomimetic uptake in cancer cells',
     f'{ME.format("Yoo, D.Y.")}, Barros, S.A., Brown, G.C., Rabot, C., Bar-Sagi, D., Arora, P.S.',
     '<em>J Am Chem Soc</em>, 2020, 142(34), 14461&ndash;14471', ''),
    (15, 'Covalent targeting of Ras G12C by rationally designed peptidomimetics',
     f'{ME.format("Yoo, D.Y.")}, Hauser, A.D., Joy, S.T., Bar-Sagi, D., Arora, P.S.',
     '<em>ACS Chem Biol</em>, 2020, 15(6), 1604&ndash;1612', ''),
    (14, 'Surface characterization and in vivo evaluation of laser sintered and machined implants followed by resorbable-blasting media process: A study in sheep',
     f'Bowers, M., {ME.format("Yoo, D.")}, Marin, C., Gil, L., Shabaka, N., Goldstein, M., Janal, M., Tovar, N., Hirata, R., Bonfante, E., Coelho, P.G.',
     '<em>Med Oral Patol Oral Cir Bucal</em>, 2016, 21(2), 206&ndash;213', ''),
    (13, 'Effect of low speed drilling on osseointegration using simplified drilling procedures',
     f'Sarendranath, A., Khan, R., Marin, C., {ME.format("Yoo, D.")}, Redisch, J., Jimbo, R., Coelho, P.G.',
     '<em>Br J Oral Maxillofac Surg</em>, 2015, 53(6), 550&ndash;556', ''),
    (12, 'Surface characterization and in vivo evaluation of dual acid-etched and grit-blasted/acid-etched implants in sheep',
     f'{ME.format("Yoo, D.")}, Marin, C., Freitas, G., Tovar, N., Bonfante, E., Teixeira, H., Janal, M., Coelho, P.G.',
     '<em>Implant Dent</em>, 2015, 24(3), 256&ndash;262', ''),
    (11, 'The effect of osteotomy dimension on osseointegration to resorbable media-treated implants: A study in sheep',
     f'Galli, S., Jimbo, R., Tovar, N., {ME.format("Yoo, D.")}, Anchieta, R.B., Yamaguchi, S., Coelho, P.G.',
     '<em>J Biomater Appl</em>, 2015, 29(8), 1068&ndash;1074', ''),
    (10, 'The physicochemical characterization and in vivo response of micro/nanoporous bioactive ceramic particulate bone graft materials',
     f'Tovar, N., Jimbo, R., Witek, L., Anchieta, R., {ME.format("Yoo, D.")}, Manne, L., Machado, L., Gangolli, R., Coelho, P.G.',
     '<em>Mater Sci Eng C</em>, 2014, 43, 472&ndash;480', ''),
    (9, 'Nanometer-scale features on micrometer-scale surface texturing: A bone histological, gene expression, and nanomechanical study',
     f'Coelho, P.G., Takayama, T., {ME.format("Yoo, D.")}, Jimbo, R., Karunagaran, S., Tovar, N., Janal, M.N., Yamano, S.',
     '<em>Bone</em>, 2014, 65, 25&ndash;32', ''),
    (8, 'Strain rate effects on the mechanical properties and fracture mode of skeletal muscle',
     f'Shapiro, M., Tovar, N., {ME.format("Yoo, D.")}, Sobieraj, R.C., Gupta, N., Branski, R., Coelho, P.G.',
     '<em>Mater Sci Eng C</em>, 2014, 39(1), 100&ndash;104', ''),
    (7, 'The effect of brain-derived neurotrophic factor on periodontal furcation defects',
     f'Jimbo, R., Tovar, N., Janal, M.N., Mousa, R., Marin, C., {ME.format("Yoo, D.")}, Teixeira, H., Anchieta, R.B., Bonfante, E.A., Konishi, A., Takeda, K., Kurihara, H., Coelho, P.G.',
     '<em>PLOS One</em>, 2014, 9(1), 1&ndash;9', ''),
    (6, 'Evaluation of bone response to various anorganic bovine bone xenografts: an experimental calvaria defect study',
     f'Tovar, N., Jimbo, R., Gangolli, R., Perez, L., Manne, L., {ME.format("Yoo, D.")}, Lorenzoni, F., Witek, L., Coelho, P.G.',
     '<em>Int J Oral Maxillofac Surg</em>, 2013, 1&ndash;10', ''),
    (5, 'Increased osseointegration effect of BMP-2 on dental implants: An in vivo study',
     f'{ME.format("Yoo, D.")}, Tovar, N., Jimbo, R., Marin, C., Anchieta, R.B., Machado, L.S., Guastaldi, F.P.S., Janal, M.N., Coelho, P.G.',
     '<em>J Biomed Mater Res A</em>, 2013, 102(6), 1921&ndash;1927', ''),
    (4, 'The effect of different surgical drilling procedures on full laser-etched microgrooves surface-treated implants: an experimental study in sheep',
     f'Jimbo, R., Tovar, N., {ME.format("Yoo, D.Y.")}, Janal, M.N., Anchieta, R.B., Coelho, P.G.',
     '<em>Clin Oral Implants Res</em>, 2013, 1&ndash;6', ''),
    (3, 'Plasma treatment maintains surface energy of the implant surface and enhances osseointegration',
     f'Guastaldi, F.S., {ME.format("Yoo, D.")}, Marin, C., Jimbo, R., Tovar, N., Zanetta-Barbosa, D., Coelho, P.G.',
     '<em>Int J Biomater</em>, 2012, 1&ndash;6', ''),
    (2, 'Adenosine signaling promotes regeneration of pancreatic beta cells in vivo',
     f'Andersson, O., Adams, B.A., {ME.format("Yoo, D.")}, Ellis, G.C., Gut, P., Anderson, R.M., German, M.S., Stainier, D.Y.R.',
     '<em>Cell Metab</em>, 2012, 15(6), 885&ndash;894', ''),
    (1, 'Biologically functional cationic phospholipid-gold nanoplasmonic carriers',
     f'Lee, S.E., Sasaki, D.Y., Perroud, T.D., {ME.format("Yoo, D.")}, Patel, K.D., Lee, L.P.',
     '<em>J Am Chem Soc</em>, 2009, 131(39), 14066&ndash;14074', ''),
]

STUDENTS = [  # (name, role, photo or None, note)
    ("Jacinta Amoakoa-Djan", "PhD Student", "jacinta-amoakoa-djan.jpg", "M.S. Chemical Engineering<br>Auburn University, 2026<br>B.S. Chemical Engineering<br>Kwame Nkrumah University of Science and Technology, 2021"),
    ("Oluwagbemisola (Elizabeth) Adeniji", "PhD Student", "oluwagbemisola-adeniji.jpg", "M.S. Biotechnology<br>Texas Tech University, 2023<br>B.S. Biochemistry<br>Federal University of Agriculture, Abeokuta, 2018<br><em>Joining Spring 2027</em>"),
]
UNDERGRADS = [  # (name, photo or None, major or None, expected graduation or None)
    ("Beatriz Lagoa", "beatriz-lagoa.jpg", "B.S. Chemical Engineering", "May 2030"),
    ("Dixon Sampson", "dixon-sampson.jpg", "B.S. Chemical Engineering", "May 2028"),
    ("Jayden Ramirez", None, "B.S. Chemical Engineering", "May 2029"),
    ("Mihal Jacob", "mihal-jacob.jpg", "B.S. Chemical Engineering", "May 2030"),
    ("Neala Corbin", None, "B.S. Chemical Engineering", "May 2029"),
    ("Rianna Chang", None, "B.S. Chemical Engineering", "May 2030"),
    ("Sabrina Gutierrez", "sabrina-gutierrez.jpg", "B.S. Chemical Engineering", "May 2030"),
    ("Alyssa Jasso", None, "B.S. Biological Systems Engineering", "May 2029"),
]

EMAILS = {
    "Jacinta Amoakoa-Djan": "jamoakoa", "Oluwagbemisola (Elizabeth) Adeniji": "oluwagbemisola.adeniji",
    "Alyssa Jasso": "alysjass", "Sabrina Gutierrez": "gut65119", "Jayden Ramirez": "jaydrami",
    "Neala Corbin": "necorbin", "Rianna Chang": "richang", "Dixon Sampson": "disampso",
    "Mihal Jacob": "mihjacob", "Beatriz Lagoa": "bbrighen",
}

def person(name, role, photo, note=""):
    src = f"assets/img/people/{photo}" if photo else "assets/img/person.svg"
    n = f"<p>{note}</p>" if note else ""
    if name in EMAILS:
        n += f'<p class="email">{EMAILS[name]} [at] ttu.edu</p>'
    r = f'<div class="role">{role}</div>' if role else ""
    return f"""      <div class="person">
        <img src="{src}" alt="{name}">
        <div class="person-text"><h3>{name}</h3>{r}{n}</div>
      </div>
"""

DOIS = {"C1": "10.1016/j.tibtech.2026.12.005", 18: "10.1038/s44286-026-00475-z", 17: "10.1073/pnas.2101027118", 16: "10.1021/jacs.0c02109", 15: "10.1021/acschembio.0c00204",
    14: "10.4317/medoral.20946", 13: "10.1016/j.bjoms.2015.03.010", 12: "10.1097/ID.0000000000000248",
    11: "10.1177/0885328214553958", 10: "10.1016/j.msec.2014.07.048", 9: "10.1016/j.bone.2014.05.004",
    8: "10.1016/j.msec.2014.02.032", 7: "10.1371/journal.pone.0084845", 6: "10.1016/j.ijom.2013.07.005",
    5: "10.1002/jbm.a.34862", 4: "10.1111/clr.12216", 3: "10.1155/2013/354125", 2: "10.1016/j.cmet.2012.04.018",
    1: "10.1021/ja904326j"}

# ---- Images shown beside papers in "Related publications" on the research pages.
# Key = paper number as in PUBS / COMMENTARIES; value = (file in assets/img/pubs/, short description)
PUB_IMAGES = {
    18: ("nce-2026-polyethylene.jpg", "Polyethylene waste is chemically depolymerized with nitric acid into mixed dicarboxylic acids, which Acinetobacter baylyi ferments into food biomass"),
    17: ("pnas-2021-sos.jpg", "A crosslinked helix dimer mimicking the Sos domain blocks Ras activation, while a single helix mimic does not"),
    16: ("jacs-2020-macropinocytosis.jpg", "Ras-driven membrane ruffling and actin remodeling form macropinosomes that carry peptidomimetics into cancer cells"),
    15: ("acscb-2020-g12c.jpg", "A covalent peptidomimetic binds Ras G12C reversibly, then its electrophile forms an irreversible linkage to the G12C cysteine"),
    "C1": ("tibtech-2026-spotlight.jpg", "Microbial physiology guides catalyst design: electrochemical CO2 conversion, a biocompatible chemical-biological interface, and fungal conversion to protein-rich food biomass"),
}

def pub_li(p, with_img=False):
    n, t, a, v, tag = p
    img = PUB_IMAGES.get(n) if with_img else None
    tg = f'<span class="tag">{tag}</span>' if tag else ""
    art = f'<a class="art-btn" href="https://doi.org/{DOIS[n]}" target="_blank" rel="noopener">[<span>Article</span>]</a>' if n in DOIS else ""
    num = str(n).lstrip("C")
    pic = (f'\n      <a class="pub-img" href="assets/img/pubs/{img[0]}" target="_blank" rel="noopener" title="Open full-size image">'
           f'<img src="assets/img/pubs/{img[0]}" alt="{img[1]}"></a>') if img else ""
    classes = (["rel"] if with_img else []) + (["has-img"] if img else [])  # with_img = research-page list (no numbers)
    cls = f' class="{" ".join(classes)}"' if classes else ""
    numspan = "" if with_img else f'<span class="n">[{num}]</span>'
    return f"""    <li{cls}>{numspan}<div>
      <div class="title">{t}{tg}</div>
      <div class="authors">{a}</div>
      <div class="venue"><span>{v}</span>{art}</div>
    </div>{pic}</li>
"""

PAGE_OF = {"commensal": "research-commensal.html", "food": "research-biomanufacturing.html", "peptides": "research-peptide-evolution.html"}

# ================================================================== HOME
tiles = "".join(f"""      <a class="tile" href="{PAGE_OF[d['id']]}">
        <div class="pic"><img src="assets/img/{d['tile']}" alt=""></div>
        <div class="body"><h3>{d['short']}</h3><p>{d['teaser']}</p><span class="more">Learn more &rarr;</span></div>
      </a>
""" for d in DIRECTIONS)

# ---- Recent publications on the home page: the 3 newest entries in PUBS (PUBS is newest-first).
# To feature a new paper, add it at the top of PUBS; optionally add a one-paragraph summary here.
SUMMARIES = {
    "C1": "A Spotlight on work by Wei and colleagues, who pair tandem electrocatalysis with fermentation of the edible fungus <em>Neurospora intermedia</em> to turn CO<sub>2</sub> into protein-rich biomass. The study shows how a microbe's physiology can guide catalyst design, since electrochemical efficiency alone does not guarantee biological productivity.",
    19: "We metabolically engineer the skin bacterium <em>S. epidermidis</em> to produce eight volatile terpenes or to degrade skin-associated fatty acids, and show the strains persist in a six-strain community on a reconstructed human epidermis.",
    18: "A hybrid chemical-biological process converts post-consumer polyethylene into dicarboxylic acids that serve as carbon feedstocks for engineered <em>Acinetobacter baylyi</em>. The bacteria transform plastic-derived carbon into protein-rich biomass and produce the micronutrients riboflavin or &beta;-carotene, demonstrating a potential route for converting plastic waste into nutritious food ingredients.",
    17: "A crosslinked helix-dimer mimic of Sos binds wild-type and oncogenic Ras, enters cells by macropinocytosis and suppresses Ras&ndash;ERK signaling in Ras-mutant cancer cells.",
}
JOURNAL_SHORT = {"Proc Natl Acad Sci USA": "PNAS"}
STATUS_TAGS = ("Accepted", "Under revision", "In press", "Submitted")

def featured_item(p):
    n, t, a, v, tag = p
    journal = re.sub(r"<[^>]+>", "", v.split("</em>")[0]).strip()
    journal = JOURNAL_SHORT.get(journal, journal)
    year = (re.search(r"(19|20)\d\d", v) or [""])[0]
    sub = f"{year} · {tag}" if tag in STATUS_TAGS else year
    art = f'<a class="art-btn" href="https://doi.org/{DOIS[n]}" target="_blank" rel="noopener">[<span>Article</span>]</a>' if n in DOIS else ""
    summary = f"<p>{SUMMARIES.get(n, '')}{art}</p>" if (n in SUMMARIES or art) else ""
    return f"""    <div class="feature">
      <div class="badge">{journal}<small>{sub}</small></div>
      <div><h3>{t}</h3><div class="authors">{a}</div>{summary}</div>
    </div>
"""
# Peer-reviewed articles only; commentaries (Spotlights etc.) go in NEWS instead.
featured = "".join(featured_item(p) for p in PUBS[:3])

# ---- News: newest first. The home page shows the 5 newest; the News page shows all.
NEWS = [
    ("Jan 13, 2027", "Professor Yoo teaches Mass Transfer (CHE 3341) at Texas Tech."),
    ("Jan 6, 2027", "Oluwagbemisola Adeniji joins the lab as our second PhD student. Welcome, Oluwagbemisola! <a href=\"people.html#graduate\">Meet the team</a>."),
    ("Dec 24, 2026", "Our plastic-to-food work is featured in <a href=\"https://news.mit.edu/2026/mit-engineers-turn-plastic-waste-into-food-ingredients-1224\" target=\"_blank\" rel=\"noopener\">MIT News</a>, with further coverage from <a href=\"https://phys.org/news/2026-12-plastic-food-ingredients.html\" target=\"_blank\" rel=\"noopener\">Phys.org</a>, <a href=\"https://interestingengineering.com/science/bacteria-turn-plastic-waste-into-nutrients\" target=\"_blank\" rel=\"noopener\">Interesting Engineering</a>, <a href=\"https://www.nanowerk.com/news2/biotech/newsid=70864.php\" target=\"_blank\" rel=\"noopener\">Nanowerk</a>, <a href=\"https://www.scinexx.de/news/biowissen/bakterien-wandeln-plastikmuell-in-lebensmittelzutaten-um/\" target=\"_blank\" rel=\"noopener\">scinexx</a> (German) and <a href=\"https://www.ithome.com/1/047/234.htm\" target=\"_blank\" rel=\"noopener\">IT之家</a> (Chinese)."),
    ("Dec 24, 2026", "Our paper, &ldquo;Polyethylene waste conversion to protein and vitamins using a chemical&ndash;biological process,&rdquo; is now published in <em>Nature Chemical Engineering</em>. <a href=\"https://doi.org/10.1038/s44286-026-00475-z\" target=\"_blank\" rel=\"noopener\">Take a look</a>."),
    ("Dec 21, 2026", "A new Spotlight article, &ldquo;Designing electrocatalysis for microbial food production,&rdquo; is now online in <em>Trends in Biotechnology</em> and appears in the February 2027 issue. <a href=\"https://doi.org/10.1016/j.tibtech.2026.12.005\" target=\"_blank\" rel=\"noopener\">Take a look</a>."),
    ("Oct 16, 2026", "Jacinta Amoakoa-Djan joins the lab as our first PhD student. Welcome, Jacinta! <a href=\"people.html#graduate\">Meet the team</a>."),
    ("Aug 25, 2026", "Professor Yoo teaches Biochemical Engineering (CHE 4363/5363) at Texas Tech."),
    ("Aug 17, 2026", f"The {LAB} opens in the Department of Chemical Engineering at Texas Tech University. We are recruiting PhD students and undergraduate researchers. <a href=\"join.html\">Learn more</a>."),
]
def news_list(items):
    return "".join(f'      <li><time>{d}</time><span>{t}</span></li>\n' for d, t in items)

page("index.html", f"{LAB} | Texas Tech Chemical Engineering",
     f"The {LAB} at Texas Tech University engineers programmable microbes for food, health and sustainability.", f"""
<section class="hero">
  <div class="container">
    <div class="kicker">Department of Chemical Engineering · Texas Tech University</div>
    <h1>Engineering programmable microbes for <span>food, health, and sustainability</span></h1>
    <p>The {LAB} builds microorganisms and synthetic biological systems with new chemical and functional capabilities. We combine synthetic biology, metabolic engineering and bioprocess engineering to work at the interfaces between microbes, their hosts and their environment.</p>
    <ul class="areas"><li>Synthetic biology</li><li>Metabolic engineering</li><li>Bioprocess engineering</li><li>Food biotechnology</li><li>Host&ndash;microbe interactions</li><li>Peptide therapeutics</li></ul>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-title"><h2>Research directions</h2><a href="research.html">All research &rarr;</a></div>
    <div class="tiles">
{tiles}    </div>
    <div class="callout" style="margin-top:32px">
      <h3>Join us</h3>
      <p style="margin:0">We are recruiting PhD students and undergraduate researchers. <a href="join.html" style="font-weight:700">See open positions</a>.</p>
    </div>
  </div>
</section>

<section class="soft">
  <div class="container">
    <div class="section-title"><h2>Recent news</h2><a href="news.html">All news &rarr;</a></div>
    <ul class="news">
{news_list(NEWS[:10])}    </ul>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-title"><h2>Recent publications</h2><a href="publications.html">All publications &rarr;</a></div>
{featured}  </div>
</section>

""")

# ================================================================== RESEARCH
PAGE_OF = {"commensal": "research-commensal.html", "food": "research-biomanufacturing.html", "peptides": "research-peptide-evolution.html"}
RELATED = {"commensal": [19], "food": ["C1", 18], "peptides": [17, 16, 15]}  # paper numbers, as in PUBS
PUB_BY_N = {p[0]: p for p in PUBS + COMMENTARIES}

found = "".join(f"""    <div class="card">
      <div class="where">{f['where']}</div>
      <h3>{f['title']}</h3>
      <p>{f['text']}</p>
      <div class="stats">{''.join(f'<div class="stat">{a}<small>{b}</small></div>' for a, b in f['stats'])}</div>
    </div>
""" for f in FOUNDATIONS)

cards = "".join(f"""      <a class="tile" href="{PAGE_OF[d['id']]}">
        <div class="pic"><img src="assets/img/{d['tile']}" alt=""></div>
        <div class="body"><div class="num" style="color:var(--red);font-weight:700;font-size:.85rem">Direction {i}</div><h3>{d['short']}</h3><p>{d['teaser']}</p><span class="more">Explore &rarr;</span></div>
      </a>
""" for i, d in enumerate(DIRECTIONS, 1))

dirlinks = "".join(f'<a href="{PAGE_OF[d["id"]]}">{d["short"]}</a>' for d in DIRECTIONS)
page("research.html", f"Research | {LAB}", f"Research directions of the {LAB}.", f"""
<div class="page-head"><div class="container">
  <h1>Research</h1>
  <p class="wide">We engineer microorganisms and synthetic biological systems with new chemical and functional capabilities, working at the microbe&ndash;environment, host&ndash;microbe and microbe&ndash;microbe interfaces. Students and postdocs draw on bioengineering, microbiology, chemical engineering, chemistry and computation.</p>
  <p class="wide" style="margin-top:14px">Our research asks a broad question: <span class="hl">how far can we extend the functional capabilities of living systems through engineering</span>?</p>
</div></div>

<section><div class="container">
  <div class="scales">
    <div class="scales-head">
      <h2>From molecules to microbial systems</h2>
      <p>Our research spans multiple biological scales. We engineer molecular interactions, cellular metabolism, and microbial ecosystems to understand how biological functions can be redesigned and integrated into increasingly complex systems.</p>
    </div>
    <img src="assets/img/scales.jpg" alt="Molecules, then microorganisms, then microbial communities">
  </div>
  <div class="more-links" style="margin-top:28px;align-items:center"><strong style="margin-right:6px">Explore our research:</strong>{dirlinks}</div>
</div></section>

<section class="soft" id="foundations"><div class="container">
  <div class="section-title"><h2>Foundations</h2></div>
  <p class="lead" style="margin-bottom:28px">The lab builds on work spanning chemical biology, metabolic engineering and bioprocessing.</p>
  <div class="found">
{found}  </div>
  <h3 style="margin-top:40px;font-family:var(--font-body);font-size:1.05rem">This foundational work was supported by</h3>
  <ul class="funders"><li>DARPA ReSource</li><li>DARPA ReVector</li><li>Bill &amp; Melinda Gates Foundation</li><li>NIH</li></ul>
</div></section>
""")

def main_fig(d):
    if not d.get("img"):
        return ""
    return f'<figure><img src="assets/img/{d["img"]}" alt="{d["alt"]}"><figcaption>{d["caption"]}</figcaption></figure>'

def extra_html(d):
    return "".join(f'<figure><img src="assets/img/{i}" alt="{a}"><figcaption>{c}</figcaption></figure>' for i, a, c in d.get("extra", []))

def featured_html(d):
    f = d.get("featured")
    if not f:
        return ""
    return f"""
<section class="soft"><div class="container featured-work">
  <div><h2>{f['title']}</h2><p>{f['text']}</p><p class="cite">{f['cite']}</p></div>
  <img src="assets/img/{f['img']}" alt="{f['alt']}">
</div>{photo_html(f)}</section>"""

def photo_html(f):
    if not f.get("photo"):
        return ""
    return f"""
<div class="container"><figure class="photo"><img src="assets/img/{f['photo']}" alt="{f['photo_caption']}"><figcaption>{f['photo_caption']}</figcaption></figure></div>"""

def fig_block(d):
    """Main figure, extras and featured work; featured goes above the figure when d['featured_first']."""
    tail = f"{main_fig(d)}\n    {extra_html(d)}"
    if d.get("featured_first"):
        return f"""</div>
</div></section>
{featured_html(d)}
<section><div class="container"><div class="direction-body">
    {tail}
  </div>
</div></section>"""
    return f"""{tail}
  </div>
</div></section>
{featured_html(d)}"""

# one page per research direction
for i, d in enumerate(DIRECTIONS, 1):
    bl = "".join(f"<li>{b}</li>" for b in d["bullets"])
    rel = "".join(pub_li(PUB_BY_N[k], with_img=True) for k in RELATED[d["id"]])
    others = "".join(f'<a href="{PAGE_OF[o["id"]]}">{o["short"]}</a>' for o in DIRECTIONS if o is not d)
    page(PAGE_OF[d["id"]], f"{d['short']} | {LAB}", d["teaser"], f"""
<div class="page-head"><div class="container">
  <div class="crumbs"><a href="research.html">Research</a> / Direction {i}</div>
  <h1>{d['title']}</h1>
</div></div>

<section><div class="container">
  <img class="banner" src="assets/img/{d.get('banner', d['tile'])}" alt="">
  <div class="direction-body">
    <div class="cols">
      <div><p class="lead" style="font-size:1.08rem">{d['intro']}</p><p><strong>Guiding question:</strong> {d['question']}</p></div>
      <div><h3 style="font-size:1.05rem;font-family:var(--font-body)">What we do</h3><ul>{bl}</ul></div>
    </div>
    {fig_block(d)}

<section class="soft"><div class="container">
  <div class="section-title"><h2>Related publications</h2><a href="publications.html">All publications &rarr;</a></div>
  <ul class="pubs">
{rel}  </ul>
</div></section>

<section><div class="container">
  <div class="section-title" style="margin-bottom:12px"><h2>More research</h2></div>
  <div class="more-links">{others}<a href="research.html#foundations">Foundations</a></div>
</div></section>
""")

# ================================================================== NEWS PAGE
page("news.html", f"News | {LAB}", f"News from the {LAB}.", f"""
<div class="page-head"><div class="container"><h1>News</h1></div></div>
<section><div class="container">
  <ul class="news">
{news_list(NEWS)}  </ul>
</div></section>
""")

# ================================================================== PEOPLE
grads = "".join(person(n, r, p, note) for n, r, p, note in STUDENTS)
ugs = "".join(person(n, "", p, f"{m or 'Major: TBD'}<br>{'Expected ' + g if g else 'Expected graduation: TBD'}") for n, p, m, g in UNDERGRADS)

page("people.html", f"People | {LAB}", f"Members of the {LAB}.", f"""
<div class="page-head"><div class="container">
  <h1>People</h1>
  <div class="pub-tools"><a href="#graduate">Graduate students</a><a href="#undergraduate">Undergraduate researchers</a><span class="disabled" aria-disabled="true" title="Coming soon">Alumni</span></div>
</div></div>

<section><div class="container">
  <div class="pi">
    <div class="pi-side">
      <img src="assets/img/people/daniel-yoo.jpg" alt="Daniel Y. Yoo">
      <div class="edu"><h3>Education</h3><ul>
        <li>Postdoc, Biological Engineering<span>Massachusetts Institute of Technology, 2026</span></li>
        <li>Ph.D., Chemistry<span>New York University, 2020</span></li>
        <li>M.S., Biomedical Engineering<span>New York University, 2013</span></li>
        <li>B.S., Bioengineering<span>University of California, Berkeley, 2009</span></li>
      </ul></div>
    </div>
    <div>
      <div class="kicker">Principal Investigator</div>
      <h2 style="margin-bottom:.15em">Daniel Y. Yoo, Ph.D.</h2>
      <div class="role">Assistant Professor, Department of Chemical Engineering</div>
      <p>Daniel Yoo joined the Department of Chemical Engineering in Texas Tech University's Edward E. Whitacre Jr. College of Engineering in 2026. His lab engineers programmable microbes for food, health and sustainability.</p>
      <p>Before Texas Tech, Daniel was a postdoctoral associate with Christopher A. Voigt in the Department of Biological Engineering at MIT. There he engineered the human skin bacterium <em>Staphylococcus epidermidis</em> to degrade skin fatty acids and make volatile terpenes, and developed a hybrid chemical-biological process that converts polyethylene waste into protein- and vitamin-rich bacterial biomass.</p>
      <p>He earned his Ph.D. in Chemistry at New York University with Paramjit S. Arora, designing peptidomimetic inhibitors of the Ras oncoprotein and showing that macropinocytosis governs their uptake into cancer cells. He also holds an M.S. in Biomedical Engineering from NYU, where he studied bone regeneration with Paulo G. Coelho, and a B.S. in Bioengineering from UC Berkeley. Between degrees he worked at UCSF with Didier Stainier on pancreatic &beta;-cell regeneration in zebrafish.</p>
      <div class="links-row"><a href="mailto:{EMAIL}">Email</a><a href="{SCHOLAR}">Google Scholar</a><a href="{LINKEDIN}">LinkedIn</a><a href="publications.html">Publications</a><a href="assets/docs/Daniel-Yoo-CV.pdf" target="_blank" rel="noopener">Curriculum Vitae</a></div>
    </div>
  </div>

</div></section>

<section class="soft" id="graduate"><div class="container">
  <h2>Graduate students</h2>
  <div class="people grads" style="margin-top:24px">
{grads}  </div>
</div></section>

<section id="undergraduate"><div class="container">
  <h2>Undergraduate researchers</h2>
  <div class="people grads" style="margin-top:24px">
{ugs}  </div>
</div></section>

""")

# ================================================================== PUBLICATIONS
page("publications.html", f"Publications | {LAB}", f"Publications of the {LAB}.", f"""
<div class="page-head"><div class="container">
  <h1>Publications</h1>
  <div class="pub-tools"><a href="#articles">Peer-reviewed articles</a><a href="#chapters">Book chapters</a><a href="#commentaries">Commentaries &amp; perspectives</a><a href="#patents">Patents</a><a href="{SCHOLAR}">Google Scholar &rarr;</a></div>
</div></div>

<section><div class="container">
  <div class="pub-group" id="articles">
    <h2>Peer-reviewed articles</h2>
    <ul class="pubs">
{''.join(pub_li(p) for p in PUBS)}    </ul>
  </div>

  <div class="pub-group" id="chapters">
    <h2>Book chapters</h2>
    <ul class="pubs">
    <li><span class="n">[1]</span><div>
      <div class="title">Hydrogen bond surrogate stabilized helices as protein-protein interaction inhibitors</div>
      <div class="authors">{ME.format("Yoo, D.Y.")}, Arora, P.S.</div>
      <div class="venue"><span><em>Protein-Protein Interaction Regulators</em>, Royal Society of Chemistry, London, 2020, 124&ndash;146</span><a class="art-btn" href="https://books.rsc.org/books/edited-volume/765/chapter-abstract/492537/Hydrogen-Bond-Surrogate-Stabilized-Helices-as" target="_blank" rel="noopener">[<span>Article</span>]</a></div>
    </div></li>
    </ul>
  </div>

  <div class="pub-group" id="commentaries">
    <h2>Commentaries &amp; perspectives</h2>
    <ul class="pubs">
{''.join(pub_li(p) for p in COMMENTARIES)}    </ul>
  </div>

  <div class="pub-group" id="patents">
    <h2>Patents</h2>
    <ul class="pubs">
    <li><span class="n">[2]</span><div><div class="title">Engineering human skin microbes to produce mosquito repellent terpenes</div><div class="venue">U.S. Patent Application 2024/023221, 2024</div></div></li>
    <li><span class="n">[1]</span><div><div class="title">Crosslinked helix dimer mimics of Sos and methods of using same</div><div class="venue">U.S. Patent Application 2024/0124539 A1, 2024</div></div></li>
    </ul>
  </div>
  <p class="footnote">* = co-first author</p>
</div></section>
""")

# ================================================================== JOIN
page("join.html", f"Join Us | {LAB}", f"Open positions in the {LAB}.", f"""
<div class="page-head"><div class="container">
  <h1>Join a new lab and help shape it</h1>
  <p class="wide">As one of the first members, you will work closely with Dr. Yoo to establish a new research program.</p>
</div></div>

<section><div class="container">
  <div class="roles">
    <div class="card">
      <div class="where">Ph.D. positions</div>
      <h3>Graduate students</h3>
      <ul>
        <li>Openings starting Fall 2027</li>
        <li>Backgrounds in chemical engineering, bioengineering, biotechnology, biology, chemistry or related fields</li>
        <li>Prior research experience is valued, but enthusiasm, independence and willingness to learn are essential</li>
        <li>Apply to the <a href="{DEPT}" style="font-weight:700">TTU Chemical Engineering graduate program</a> and mention the {LAB}</li>
      </ul>
    </div>
    <div class="card">
      <div class="where">Undergraduate research</div>
      <h3>Undergraduates</h3>
      <ul>
        <li>Open to Texas Tech students in any related major</li>
        <li>No prior research experience necessary</li>
        <li>Enthusiasm, independence and willingness to learn are essential</li>
        <li>Hands-on training in synthetic biology, microbiology, organic chemistry, and bioprocessing</li>
      </ul>
    </div>
    <div class="card">
      <div class="where">Who we're looking for</div>
      <h3>Curious collaborators</h3>
      <ul>
        <li>Excited by interdisciplinary research across engineering, biology and chemistry</li>
        <li>Interested in microbial food, sustainable biomanufacturing, or commensal and microbiome engineering</li>
        <li>Eager to help build the culture of a new lab</li>
      </ul>
    </div>
  </div>
</div></section>

<section class="soft" style="padding-top:0;border-top:0"><div class="container" style="padding-top:56px">
  <div class="callout" style="background:#fff">
    <h3>Interested in joining?</h3>
    <p>Email Dr. Daniel Yoo at <a href="mailto:{EMAIL}" style="font-weight:700">{EMAIL}</a> with your CV and a cover letter that briefly describes your research interests.</p>
    <p style="margin:0;color:var(--muted)">Read about our <a href="research.html" style="font-weight:700">research directions</a> and <a href="publications.html" style="font-weight:700">publications</a> first, and tell us which questions excite you.</p>
  </div>
</div></section>
""")

# ================================================================== BSE PAGE
BSE_PROGRAM = "https://www.ttu.edu/programs/bachelors/biological-systems-engineering/"
BSE_APPLY = "https://www.depts.ttu.edu/coe/admissions/biological-systems-engineering.php"

# ---- BSE career outlook (figures copied from the Modern Campus Pathways / Lightcast
# widget on TTU's BSE program page, Texas, CIP 14.4501; update CAREER_RETRIEVED when refreshed)
CAREER_RETRIEVED = "December 2026"
CAREER_STATS = [("173,820", "Currently employed"), ("$115,921", "Average salary"), ("3,517", "Job postings")]
CAREER_TREND = [(2023, 170189), (2024, 174674), (2025, 173820), (2026, 178516),
                (2027, 182463), (2028, 185882), (2029, 188737), (2030, 190817)]
CAREER_GROWTH = [("4.9%", "Past growth", "2023&ndash;2026"), ("6.9%", "Projected growth", "2026&ndash;2030")]
CAREER_OCC = [("Architectural and Engineering Managers", 170539), ("Engineers, All Other", 116785),
              ("Bioengineers and Biomedical Engineers", 92601), ("Postsecondary Teachers", 83761)]

def career_chart():
    W, H, L, R, T, B = 520, 230, 62, 14, 14, 44
    lo, hi = 165000, 195000
    xs = lambda i: L + i * (W - L - R) / (len(CAREER_TREND) - 1)
    ys = lambda v: T + (hi - v) * (H - T - B) / (hi - lo)
    out = [f'<svg class="trend" viewBox="0 0 {W} {H}" role="img" aria-label="Employment in Texas: ' +
           ", ".join(f"{y}: {v:,}" for y, v in CAREER_TREND) + ' (2027 onward projected)">']
    for v in (170000, 180000, 190000):
        out.append(f'<line x1="{L}" x2="{W-R}" y1="{ys(v):.1f}" y2="{ys(v):.1f}" class="grid"/>'
                   f'<text x="{L-8}" y="{ys(v)+4:.1f}" text-anchor="end">{v:,}</text>')
    pts = [(xs(i), ys(v)) for i, (_, v) in enumerate(CAREER_TREND)]
    k = 3  # index of 2026: last actual point
    out.append('<polyline class="actual" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts[:k+1]) + '"/>')
    out.append('<polyline class="proj" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts[k:]) + '"/>')
    for i, ((x, y), (yr, v)) in enumerate(zip(pts, CAREER_TREND)):
        cls = "actual" if i <= k else "proj"
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" class="{cls}"><title>{yr}: {v:,}</title></circle>'
                   f'<text x="{x:.1f}" y="{H-B+20}" text-anchor="middle">{yr}</text>')
    out.append(f'<text x="{(L+W-R)/2:.0f}" y="{H-4}" text-anchor="middle" class="cap">Annual employment (dashed = projected)</text></svg>')
    return "".join(out)

def career_widget():
    top = CAREER_OCC[0][1]
    stats = "".join(f'<div class="stat"><strong>{n}</strong><span>{l}</span></div>' for n, l in CAREER_STATS)
    growth = "".join(f'<div class="stat"><strong>{n}</strong><span>{l}</span><em>{y}</em></div>' for n, l, y in CAREER_GROWTH)
    occ = "".join(f'<li><div class="occ-row"><span>{n}</span><strong>${v:,}</strong></div>'
                  f'<div class="bar"><i style="width:{100*v/top:.0f}%"></i></div></li>' for n, v in CAREER_OCC)
    return f"""  <div class="career-card">
    <div class="career-head"><span>Biological Systems Engineering</span><span class="loc">Texas, USA</span></div>
    <div class="career-grid">
      <div class="career-block"><h3>Overview</h3><div class="stats">{stats}</div></div>
      <div class="career-block"><h3>Employment trends</h3><div class="trend-wrap"><div class="stats col">{growth}</div>{career_chart()}</div></div>
      <div class="career-block wide-block"><h3>Top occupations by income</h3><ul class="occ">{occ}</ul>
        <p class="note">Salaries are median (50th percentile) annual pay in Texas.</p></div>
    </div>
    <p class="career-src">Data: Lightcast, via Modern Campus Pathways on TTU&rsquo;s <a href="{BSE_PROGRAM}" target="_blank" rel="noopener">BSE program page</a> (retrieved {CAREER_RETRIEVED}). See that page for the live, searchable version.</p>
  </div>"""

page("bse.html", f"Biological Systems Engineering (BSE) | {LAB}", "Biological Systems Engineering at Texas Tech University.", f"""
<div class="page-head"><div class="container">
  <h1>Biological Systems Engineering (BSE)</h1>
  <div class="pub-tools"><a href="{BSE_PROGRAM}" target="_blank" rel="noopener">Program details &#8599;</a><a href="{BSE_APPLY}" target="_blank" rel="noopener">How to apply &#8599;</a></div>
</div></div>

<section><div class="container">
  <div class="direction-body"><div class="cols">
    <div>
      <h2>What is BSE?</h2>
      <p class="lead" style="font-size:1.05rem">Biological Systems Engineering combines engineering principles with the biological, chemical and agricultural sciences to develop sustainable solutions for food production, renewable energy, biomaterials and environmental challenges.</p>
      <p>Students build a foundation in biology, chemistry, math and engineering, then specialize in a concentration. Sophomore coursework is similar to Chemical Engineering, and students can switch between related majors with advising.</p>
    </div>
    <div>
      <h3 style="font-size:1.05rem;font-family:var(--font-body)">Program at a glance</h3>
      <ul>
        <li>B.S. in Biological Systems Engineering, 128 credit hours (typically four years)</li>
        <li>Accelerated B.S./M.S. in Bioengineering: complete both degrees in five years (apply in your third year)</li>
        <li>Merit scholarships at admission, plus college and Chemical Engineering department scholarships</li>
        <li>First ABET accreditation review planned for Fall 2029, applying retroactively to recent graduates</li>
        <li>Student chapters of the American Institute of Chemical Engineers (AIChE) and the Biomedical Engineering Society (BMES)</li>
      </ul>
    </div>
  </div></div>
</div></section>

<section class="soft"><div class="container">
  <h2>Concentrations</h2>
  <div class="roles four" style="margin-top:24px">
    <div class="card"><h3>Food &amp; bioprocess engineering</h3><p>Food production, processing, safety and bioproducts.</p><a class="catalog-link" href="https://catalog.ttu.edu/preview_program.php?catoid=26&amp;poid=18421" target="_blank" rel="noopener">Course catalog &#8599;</a></div>
    <div class="card"><h3>Nutritional sciences</h3><p>Nutrition across the life cycle and nutrition technology for human physiology and disease.</p><a class="catalog-link" href="https://catalog.ttu.edu/preview_program.php?catoid=26&amp;poid=18423" target="_blank" rel="noopener">Course catalog &#8599;</a></div>
    <div class="card"><h3>Agricultural engineering</h3><p>Modern agriculture, natural resources and environmental sustainability.</p><a class="catalog-link" href="https://catalog.ttu.edu/preview_program.php?catoid=26&amp;poid=18406" target="_blank" rel="noopener">Course catalog &#8599;</a></div>
    <div class="card"><h3>Fiber &amp; biopolymer engineering</h3><p>Natural fibers, biopolymers and bio-based materials, from raw cotton fiber to finished textiles.</p><a class="catalog-link" href="https://catalog.ttu.edu/preview_program.php?catoid=26&amp;poid=18407" target="_blank" rel="noopener">Course catalog &#8599;</a></div>
  </div>
</div></section>

<section><div class="container">
  <h2>Career Paths &amp; Salary Ranges</h2>
  <p class="wide">Graduates are prepared for careers in renewable energy, food and bioprocess engineering, agricultural technology, environmental consulting and manufacturing, or for graduate study.</p>
{career_widget()}
</div></section>
""")

# ================================================================== 404
page("404.html", f"Page not found | {LAB}", "Page not found.", """
<section><div class="container" style="text-align:center;padding:60px 0;">
  <h1>Page not found</h1>
  <p>Sorry, that page doesn't exist.</p>
  <a class="btn" href="index.html">Back to home</a>
</div></section>
""")
print("built")
