#!/usr/bin/env python3
"""Build the World Bank IT Systems Support Analyst interview EPUB."""
from __future__ import annotations

import html
import re
import shutil
import zipfile
from pathlib import Path

BUILD = Path(__file__).resolve().parent
OUT = BUILD.parent / "Meshack Ariri World Bank Interview Prep.epub"
BOOK_ID = "urn:uuid:meshack-ariri-wbg-itssa-2026-11-v3"
TITLE = "Friday Ready: World Bank IT Systems Support Analyst"

CSS = """
body { font-family: Georgia, "Times New Roman", serif; line-height: 1.55; margin: 1.2em; color: #111; }
h1 { font-size: 1.5em; color: #0b1f3a; margin: 0 0 0.6em; }
h2 { font-size: 1.1em; color: #0b1f3a; margin: 1.6em 0 0.4em; }
p { margin: 0.6em 0; }
.scene { font-style: italic; color: #444; }
.say { background: #f4f1ea; border-left: 4px solid #c9a66b; padding: 0.6em 0.9em; }
.why { color: #243b55; }
"""


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def scene(text: str) -> str:
    return f'<p class="scene">{esc(text)}</p>'


def para(text: str) -> str:
    return f"<p>{esc(text)}</p>"


def qa(question: str, answer: str, why: str) -> str:
    return (
        f"<h2>{esc(question)}</h2>\n"
        f'<p class="say">{esc(answer)}</p>\n'
        f'<p class="why"><strong>Why it works.</strong> {esc(why)}</p>'
    )


CHAPTERS: list[tuple[str, str, list[str]]] = []


def chapter(stem: str, title: str, *parts: str) -> None:
    CHAPTERS.append((stem, title, list(parts)))


chapter(
    "before",
    "Before You Join",
    para(
        "The interview is thirty minutes, so most answers should take about a minute. "
        "The shaded paragraph is what you say. The paragraph under it is the reasoning, so you can "
        "say it in your own words without sounding rehearsed."
    ),
    para(
        "Get the two relationships right, because the panel will notice if you blur them. "
        "Avitech Solutions is your employer, and the CV says so: you are a Network Engineer Consultant there. "
        "EITI is separate. You take on special projects with EITI as a contractor on a need basis, which is how "
        "Bram knows your work and why this assignment comes through him. Before Friday, ask Bram which EITI "
        "work he is happy for you to mention, and do not describe projects beyond what you actually did."
    ),
    para(
        "Two more things stay fixed. You have about three and a half years of IT support, from April 2023, and "
        "you say that number plainly. And Bram told you the client wants someone good with people, so every "
        "technical answer should end with what the person experienced, not only what the system did."
    ),
)

chapter(
    "opening",
    "Chapter 1: The Opening",
    scene("Friday. The call connects, someone thanks you for joining, and the first question comes."),
    qa(
        "Tell us about yourself.",
        "I’m Meshack Ariri, and I keep people working when systems want to fall over. I’m a Network Engineer "
        "Consultant at Avitech Solutions, where I support customer connectivity, cloud services and the ticketing "
        "desk, and I take on special projects with EITI as a contractor when they need support. Before that I spent "
        "three and a half years at PATH, from ICT Intern to ICT Associate to Health Informatics and HMIS Officer, "
        "supporting about 120 users across seven offices. What ties it together is that I fix the problem and leave "
        "the person more confident than when they called.",
        "It opens with a line they will remember, places both current relationships cleanly in one sentence, proves "
        "growth with the PATH ladder, and ends on people, which is what Bram said they are hiring for. It is a "
        "summary of value, not a list of dates.",
    ),
    qa(
        "Why this role?",
        "Because this job is the part of IT I’m best at: making sure people with important work are never stopped by "
        "their tools. In a development institution, a failed link or a dead laptop before a mission call does not just "
        "inconvenience someone, it delays decisions. I’ve worked where downtime affected health facilities, so I take "
        "that seriously, and I’d like to bring the same standard to the Bank’s country office.",
        "It shows you understand the stakes of their work rather than talking about what you want from them. The "
        "health facility line turns your past into evidence that you already work where downtime matters.",
    ),
    qa(
        "Walk us through your current work.",
        "At Avitech I run the ticketing side of customer connectivity: services that are down, lines that are slow, and "
        "calls that break up. I also install home networks and customer equipment and support cloud services for "
        "clients. Separately, I work with EITI on special projects as a contractor when they need extra hands. Being on "
        "a live support queue every day keeps me sharp, and seeing the ISP side of a link makes me better at "
        "escalating to one.",
        "Employer first, contractor second, each in its own sentence, so nobody confuses them. The closing insight, that "
        "working at an ISP makes you better at escalating to one, connects your current job directly to the ISP-link "
        "duty in their terms of reference.",
    ),
)

chapter(
    "people",
    "Chapter 2: People",
    scene("Bram warned you this is the real test. The questions turn from what you know to how you treat people."),
    qa(
        "How do you handle a frustrated senior staff member?",
        "I let them finish, because most frustration is the feeling of not being heard. Then I tell them what I’m going "
        "to do and how long it should take, and I start while they’re still with me. If it has to be escalated, I say so "
        "plainly, give a time I’ll come back, and come back even if I have no news yet. Senior people don’t need me to be "
        "fast as much as they need me to be predictable.",
        "The last sentence is the insight panels remember. It shows you understand that trust comes from keeping promises "
        "about time, not from rushing. Everything before it is a method they can picture you using.",
    ),
    qa(
        "A visiting mission member can’t connect to VPN fifteen minutes before a videoconference. What do you do?",
        "First I separate the meeting from the fault. I get them into the call another way, a spare laptop, the room "
        "system or a dial-in, so the meeting starts on time. Then I work the VPN: their credentials and MFA, the network "
        "they’re on, the client version, and whether anyone else is affected. If it’s beyond a local fix, I escalate with "
        "what I’ve tested. Their deadline comes before my curiosity about the root cause.",
        "Visiting missions are named in the terms of reference, and this answer shows priority judgement: protect the "
        "person’s outcome first, then diagnose methodically. The closing line shows maturity without sounding scripted.",
    ),
    qa(
        "How do you explain technical problems to non-technical staff?",
        "I describe what the person will notice, not what the system is doing. Instead of saying the DHCP lease failed, I "
        "say the laptop asked the network for an address and didn’t get one, so we’ll ask again. Then I tell them what to "
        "do if it happens tomorrow. If they can repeat the fix back to me, I’ve explained it properly.",
        "The terms of reference ask for someone who translates technical material into plain language. You demonstrate it "
        "inside the answer instead of claiming it, and the test at the end shows you check understanding.",
    ),
    qa(
        "How do you plan and deliver user training?",
        "I start from the tickets. Whatever people keep calling about is the training agenda. At PATH I ran more than "
        "fifteen sessions and trained over eighty staff, keeping each one short, practical and on their own devices, with "
        "a one-page guide they could keep. The measure I care about is whether that question stops coming back to the desk.",
        "Linking training to ticket data sounds strategic, the numbers are real, and judging training by fewer repeat "
        "calls shows you think about outcomes rather than attendance.",
    ),
    qa(
        "The terms of reference mention outreach such as IT expos. How would you approach that?",
        "I see outreach as adoption work. A new tool only helps if people use it, so I’d build short demonstrations around "
        "problems staff already have, run them where people work, and follow up with the teams who hold back. I’ve done "
        "that kind of outreach through training sessions and floor support, and I’d enjoy helping make it a regular event.",
        "It reframes an expo as its purpose, adoption, which is the smart way to answer. It stays honest about what you "
        "have done and shows willingness to grow it.",
    ),
)

chapter(
    "desk",
    "Chapter 3: The Technical Desk",
    scene("Now they test whether the person they like can actually run the office."),
    qa(
        "Staff report the internet is slow across the whole office. Walk us through it.",
        "I first find out whether it’s everyone or a few people, and everything or one service. If it’s one person, I look "
        "at their device and Wi-Fi. If it’s the whole office, I test at the router, check the ISP link and bandwidth use, "
        "and look for something on our own network saturating it. If the link itself is at fault, I call the provider with "
        "times and test results, and I tell staff what’s happening and when they’ll hear from me next.",
        "Scoping first is what separates an analyst from someone who reboots things. Checking your own network before "
        "blaming the provider shows judgement, and ending on staff communication keeps the people focus.",
    ),
    qa(
        "Tell us about your network administration experience.",
        "At PATH I looked after office networks across seven offices: Wi-Fi, LAN, DNS, DHCP, VPN and Cisco Meraki. When a "
        "facility couldn’t wait for cabling, I put ISP SIMs into routers and set the APNs so the site still had a working "
        "local network. I also ran several servers and network controllers together on Proxmox. Now at Avitech I sit on the "
        "other side of the ISP link, which helps me write escalations a provider can actually act on.",
        "The SIM and APN story shows problem solving beyond the textbook, Proxmox shows depth, and the closing line turns "
        "your current job into an advantage for their circuit-monitoring duty.",
    ),
    qa(
        "How do you set up and support standard hardware?",
        "I build every device to the same standard so support stays predictable: the image, the accounts, the required "
        "software, the printer and scanner connections. I test it the way the user will use it, then hand it over with a "
        "two-minute walkthrough. Across my PATH roles that was more than 250 devices. Standardisation is what lets one "
        "person support many.",
        "It answers the hardware duty directly, the number is real, and the last line shows you understand why standards "
        "exist, which matters to an institution with client-standard equipment.",
    ),
    qa(
        "This role supports WebEx, Jabber and cloud collaboration. What is your experience?",
        "My daily collaboration platform has been Microsoft Teams, and WebEx and Jabber are the same family of tools with "
        "the same weak points: audio devices, screen sharing, the client version and the network. For any important call I "
        "test the room or laptop beforehand, keep a fallback such as a dial-in ready, and stay for the first few minutes. "
        "Most videoconference problems are prevented, not fixed.",
        "You frame the named tools by the job they do and the platform you know, without claiming hands-on time you do not "
        "have. The last sentence shows you think ahead, which is exactly what conferencing support needs.",
    ),
    qa(
        "Which ticketing systems have you used?",
        "Freshdesk and Zoho Desk at PATH, at about twenty tickets a week, plus Jira Service Management. ServiceNow follows "
        "the same discipline: log it clearly, keep the user updated, and record the resolution so the next person benefits. "
        "The tool changes, but the habit doesn’t.",
        "Many Bank IT seats use ServiceNow. You show you can work in it quickly by naming the habits that transfer, rather "
        "than apologising for the brand.",
    ),
)

chapter(
    "control",
    "Chapter 4: Vendors, Security and Assets",
    scene("The panel moves to the parts of the job that protect the institution."),
    qa(
        "A vendor isn’t resolving a fault and staff are affected. What do you do?",
        "I make sure the vendor has everything it needs: the times, the tests and the impact. Then I agree the next update "
        "time with them and hold them to it, escalating through the contract contact if it slips. Meanwhile I keep staff "
        "informed and give them a workaround where I can. The vendor owns the fix, but I own the communication.",
        "This covers vendor management and escalation together, and the final line shows ownership even when the work sits "
        "with someone else.",
    ),
    qa(
        "A senior staff member asks you to switch off MFA because it’s inconvenient. How do you handle it?",
        "I don’t bypass the policy, but I don’t just say no either. I find out what is actually annoying them, usually too "
        "many prompts or a changed phone, and fix that within the policy, for example by setting up the authenticator "
        "properly or adding a second method. People work around security when it’s painful, so making it less painful is "
        "part of protecting the system.",
        "It shows firmness on information security, which the terms of reference require, and people skills at the same "
        "time. The insight about why people bypass controls is what makes it a smart answer.",
    ),
    qa(
        "How do you keep inventory accurate and work with procurement?",
        "Inventory stays accurate only if it’s updated the moment equipment moves, so I make the update part of the "
        "handover itself, not a job for later. At PATH I kept records for more than 250 devices. For procurement, I turn a "
        "technical need into a clear request with vendor quotes, then follow it to delivery and sign-off, so the resource "
        "management team can approve it without chasing me.",
        "It covers inventory, unit charges and procurement in one answer, and the method of updating at handover shows you "
        "know why inventories usually go wrong.",
    ),
    qa(
        "Two urgent requests arrive at once. How do you decide?",
        "I ask which one stops someone from doing time-critical work. A director about to present comes before a printer "
        "that can wait an hour, even if the printer ticket came first. I give the second person an honest time and a "
        "workaround if there is one, so nobody is left guessing. Priority is about impact and deadlines, not who asked first "
        "or loudest.",
        "Clear decision rule, a concrete example, and care for the person who waits. That combination is what working "
        "under pressure looks like.",
    ),
)

chapter(
    "hard",
    "Chapter 5: The Hard Questions",
    scene("Near minute twenty, someone looks at the CV more closely."),
    qa(
        "The minimum is five years. How do you see your experience?",
        "I have about three and a half years of continuous IT support, from April 2023 at PATH through to Avitech now, and I "
        "won’t round that up. What I’d ask you to weigh is how closely that time matches this role: end-user support, office "
        "networks, ISP escalation, training, inventory and vendors, across seven offices and more than fifty health "
        "facilities. I also took on bigger roles twice in that period, which says something about how quickly I learn.",
        "Honesty here protects you, because the CV you signed certifies its accuracy. You then move the conversation from "
        "years to fit and growth, which is where you are strong.",
    ),
    qa(
        "Your CV lists Avitech. Where does EITI fit?",
        "Avitech is my employer, and that’s what the CV records. EITI is a separate engagement: I take on special projects "
        "with them as a contractor when they need support, which is how Bram knows my work. The two don’t conflict, and this "
        "assignment would come through EITI.",
        "This is the catch, and it needs one calm, clear answer. Employer and contractor are different relationships, and "
        "saying so directly shows you have nothing to hide.",
    ),
    qa(
        "If selected, can you commit to this assignment?",
        "Yes. I confirmed my availability on the CV, and I would give this assignment my full attention from the start date.",
        "Decide before Friday what happens to the Avitech role if you are selected, so this answer is true and you can say it "
        "without hesitation.",
    ),
    qa(
        "You interviewed with us before. What has changed?",
        "I took the outcome seriously and looked at where I fell short. I now present my experience against your terms of "
        "reference rather than as a list of tools, and I’ve kept building on a live support desk since then. I’m grateful to "
        "be considered again.",
        "It is humble without being weak, shows you learn from feedback, and thanks them, which panels notice.",
    ),
    qa(
        "What is a weakness you are working on?",
        "I tend to hold on to a problem because I want to solve it myself. I’ve learned to give myself a time limit, and once "
        "I pass it I escalate with my notes while still owning the update to the user. It gets people working sooner.",
        "A real weakness with a working fix, and the fix supports the escalation model in their terms of reference.",
    ),
    qa(
        "What are your rate expectations?",
        "Since this assignment would come through EITI, I’d prefer to agree the rate with Bram within the contract. I’m "
        "confident we can reach a fair figure once the scope is clear.",
        "The contract runs through EITI, so this keeps the number with the right person. If Bram asks you directly, do not go "
        "below your previous PATH package of KES 105,000 a month plus the value of medical and house allowance.",
    ),
)

chapter(
    "close",
    "Chapter 6: Your Questions and the Close",
    scene("With a few minutes left, they ask whether you have questions."),
    para(
        "Ask two of these. Ask what success would look like in this seat after the first three months. Ask how the "
        "country office decides what is fixed locally and what goes to the central teams. Ask which collaboration and "
        "service management tools you should be strongest in from the first week. Each one shows you are already "
        "thinking about doing the job well."
    ),
    qa(
        "Is there anything else you would like to add?",
        "Only that I understand this role is about people as much as technology. When something breaks, the staff member "
        "should feel looked after, not processed. That’s how I’ve worked so far, and it’s how I would work for you.",
        "It ends on the quality Bram said they want, in one memorable contrast. Then stop and thank them.",
    ),
    para(
        "After the call, send Bram a short thank-you the same day, mention one moment from the conversation, and say you "
        "remain available."
    ),
)

chapter(
    "night",
    "The Night Before",
    para(
        "Read the opening chapter and the hard questions aloud once each. Say the introduction three times until it "
        "sounds like you talking rather than reading. Confirm the call link and time with Bram, charge everything, and "
        "pick a quiet room. Then stop preparing and sleep. On Friday you only need to be the person who already keeps "
        "people working when systems want to fall over."
    ),
)


def page(title: str, body: str) -> str:
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
        '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en">\n'
        f'<head><meta charset="utf-8"/><title>{esc(title)}</title>'
        '<link rel="stylesheet" type="text/css" href="style.css"/></head>\n'
        f"<body>\n{body}\n</body>\n</html>\n"
    )


def build() -> Path:
    oebps = BUILD / "OEBPS"
    meta = BUILD / "META-INF"
    if oebps.exists():
        shutil.rmtree(oebps)
    oebps.mkdir(parents=True)
    meta.mkdir(parents=True, exist_ok=True)

    (BUILD / "mimetype").write_text("application/epub+zip", encoding="utf-8")
    (meta / "container.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
        '  <rootfiles><rootfile full-path="OEBPS/content.opf" '
        'media-type="application/oebps-package+xml"/></rootfiles>\n</container>\n',
        encoding="utf-8",
    )
    (oebps / "style.css").write_text(CSS, encoding="utf-8")

    title_body = (
        f"<h1>{esc(TITLE)}</h1>\n"
        + para("Interview preparation for Meshack Ariri, November 2026.")
        + "\n"
        + para("Contractor route through EITI Africa. Thirty minutes. Friday.")
    )
    (oebps / "title.xhtml").write_text(page(TITLE, title_body), encoding="utf-8")

    manifest = [
        '<item id="css" href="style.css" media-type="text/css"/>',
        '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
        '<item id="title" href="title.xhtml" media-type="application/xhtml+xml"/>',
    ]
    spine = ['<itemref idref="title"/>']
    nav_items = []
    ncx_points = []

    for i, (stem, title, parts) in enumerate(CHAPTERS, start=1):
        fname = f"{stem}.xhtml"
        body = f"<h1>{esc(title)}</h1>\n" + "\n".join(parts)
        (oebps / fname).write_text(page(title, body), encoding="utf-8")
        manifest.append(f'<item id="{stem}" href="{fname}" media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="{stem}"/>')
        nav_items.append(f'<li><a href="{fname}">{esc(title)}</a></li>')
        ncx_points.append(
            f'<navPoint id="n{i}" playOrder="{i}"><navLabel><text>{esc(title)}</text></navLabel>'
            f'<content src="{fname}"/></navPoint>'
        )

    nav_body = '<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>' + "".join(nav_items) + "</ol></nav>"
    (oebps / "nav.xhtml").write_text(page("Contents", nav_body), encoding="utf-8")
    manifest.append('<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>')

    (oebps / "content.opf").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" unique-identifier="BookId" version="3.0" xml:lang="en">\n'
        '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
        f'<dc:identifier id="BookId">{BOOK_ID}</dc:identifier>'
        f"<dc:title>{esc(TITLE)}</dc:title><dc:creator>Meshack Ariri</dc:creator><dc:language>en</dc:language>"
        '<meta property="dcterms:modified">2026-11-25T20:00:00Z</meta></metadata>\n'
        "<manifest>" + "".join(manifest) + "</manifest>\n"
        '<spine toc="ncx">' + "".join(spine) + "</spine>\n</package>\n",
        encoding="utf-8",
    )
    (oebps / "toc.ncx").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
        f'<head><meta name="dtb:uid" content="{BOOK_ID}"/></head>'
        f"<docTitle><text>{esc(TITLE)}</text></docTitle><navMap>" + "".join(ncx_points) + "</navMap></ncx>\n",
        encoding="utf-8",
    )

    if OUT.exists():
        OUT.unlink()
    with zipfile.ZipFile(OUT, "w") as zf:
        zf.write(BUILD / "mimetype", "mimetype", compress_type=zipfile.ZIP_STORED)
        zf.write(meta / "container.xml", "META-INF/container.xml", compress_type=zipfile.ZIP_DEFLATED)
        for path in sorted(oebps.iterdir()):
            zf.write(path, f"OEBPS/{path.name}", compress_type=zipfile.ZIP_DEFLATED)
    return OUT


if __name__ == "__main__":
    out = build()
    text = " ".join(" ".join(parts) for _, _, parts in CHAPTERS)
    print(out)
    print("chapters", len(CHAPTERS), "questions", text.count("<h2>"))
    print("long dashes", len(re.findall("[\u2014\u2013]", text)))
    print("words", len(re.sub("<[^>]+>", " ", text).split()))
