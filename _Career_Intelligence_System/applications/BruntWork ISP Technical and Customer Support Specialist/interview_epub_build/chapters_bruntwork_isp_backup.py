"""Content for the BruntWork ISP Technical and Customer Support Specialist interview EPUB."""

OUT_NAME = "Meshack Ariri BruntWork ISP Interview Prep.epub"
BOOK_ID = "urn:uuid:meshack-ariri-bruntwork-isp-2026-11"
TITLE = "Always Connected: BruntWork ISP Technical and Customer Support Specialist"
TITLE_LINES = [
    "Interview preparation for Meshack Ariri, November 2026.",
    "US ISP client through BruntWork. After-hours, weekends and overflow on Pacific and Texas time.",
]

CHAPTERS = [
    ("before", "Before You Join", [
        ("p", "This book prepares you for the BruntWork client interview for the ISP support seat. The client covers "
              "residential, commercial and government customers by phone, email and tickets, after hours, at weekends "
              "and on weekday overflow, alongside a US operations team. The shaded paragraph under each question is what "
              "you say. The paragraph under it is the reasoning, so you can say it in your own words."),
        ("p", "Your strongest card is Avitech Solutions. You are a Network Engineer Consultant there, and Avitech is an ISP "
              "that also takes support contracts for ISP-related issues from clients outside Kenya. That means you already "
              "work a live ISP queue that includes international customers. Say it plainly and do not decorate it. Do not "
              "name countries or clients you have not been told you can name, and do not call Avitech a large carrier."),
        ("p", "Know your timeline cold, because the CV BruntWork holds was built on 18 November, before your dates were "
              "settled. It shows PATH as current and Avitech without dates. The truth is PATH from April 2023 to 30 "
              "September 2026, and Avitech from October 2026 to now. If they read the CV aloud, correct it calmly: the PATH "
              "role ended on 30 September, and you moved to Avitech in October. On that CV the PATH line reads Network "
              "Engineer, which is the work; PATH HR records the title as Health Informatics / HMIS Officer if anyone checks."),
        ("p", "Three limits keep you safe. You have not worked a US night roster yet, so talk about readiness, not history. "
              "Do not claim a home UPS you have not set up. And keep tickets at about twenty a week, never a day."),
        ("p", "The time zones you must know without thinking: Pacific is eleven hours behind Kenya, so the 8:00 AM to 5:00 PM "
              "training window is 7:00 PM to 4:00 AM in Kenya. Texas in winter is nine hours behind, so 8:00 AM to 5:00 PM "
              "Central is 5:00 PM to 2:00 AM in Kenya."),
    ]),
    ("opening", "Chapter 1: The Opening", [
        ("scene", "Evening in Kisumu, morning in the US. The call connects, the client introduces the team, and the first "
                  "question arrives."),
        ("qa", "Tell us about yourself.",
         "I’m Meshack Ariri, and I keep people connected when their service wants to fall over. I’m a Network Engineer "
         "Consultant at Avitech Solutions, an ISP that also handles support contracts for ISP issues from clients outside "
         "Kenya, so my queue includes international customers. I diagnose services that are down, slow or breaking up, "
         "install customer equipment, and escalate with clean test results. Before that I spent three and a half years at "
         "PATH supporting more than 120 users and over fifty facilities by phone and ticket.",
         "It opens with a line they will remember, lands the international ISP point in the second sentence because that is "
         "what this client wants, and closes with years of phone and ticket support so the recent ISP seat sits on a long "
         "foundation."),
        ("qa", "Why this role?",
         "Because it is exactly the work I do every day, a customer whose internet has stopped, a ticket and a clean "
         "escalation, and it puts me where an after-hours caller needs it most. At night or at a weekend the customer often "
         "has nobody else to call, and the person who answers decides whether their evening is ruined or rescued. I want to "
         "be that person for your customers.",
         "It ties the job to something you care about rather than to pay or remote work, and it shows you understand why "
         "after-hours support matters more to a customer than daytime support."),
        ("qa", "Walk us through your current work at Avitech.",
         "I work the support desk for customer connectivity. The most common tickets are a service that is down, a line that "
         "is connected but slow, and voice calls that break up. I test at the router and on the customer’s device, fix what "
         "can be fixed remotely, and escalate the rest with the time and the results. I also install home networks and "
         "customer equipment and support cloud services for clients. Because Avitech takes support contracts from ISPs "
         "outside Kenya, some of that queue is international.",
         "Concrete, in the order of the client’s own work, and the international point is stated as a fact of the job, not "
         "as a boast."),
        ("qa", "What experience do you have with international ISP providers?",
         "Avitech takes on support for ISP-related issues from providers outside Kenya, so I work tickets for customers in "
         "other markets alongside our own. That has taught me to write a ticket someone in another country and time zone can "
         "act on without calling me, and to keep the customer updated even when the fix sits with a team I never meet. Your "
         "US operations team would be the same pattern.",
         "This is the client’s key requirement, so the answer connects what you do at Avitech to their exact setup: a remote "
         "desk feeding a US operations team. Do not name countries unless you have been told you can."),
        ("qa", "Why remote contract work through BruntWork?",
         "I do my best work on a focused queue, and remote support is already how I work: at Avitech I support customers I "
         "never see, and at PATH I supported field teams by phone. A contract tied to clear KPIs suits me, because I like "
         "being measured on whether customers were looked after.",
         "It shows remote work is proven, not a wish, and it welcomes measurement, which reassures a client running KPIs."),
    ]),
    ("troubleshooting", "Chapter 2: Troubleshooting Connectivity", [
        ("scene", "Now the client checks whether you can actually find a fault on a call."),
        ("qa", "A customer calls to say they have no internet at all. Walk us through it.",
         "First I confirm the account and ask what changed, a storm, a move, a power cut. Then I check whether it is every "
         "device or one, and I have them read me the router lights. Power, cables and a restart come next. If the router "
         "still shows no service, I check our side for an outage in their area before treating it as their fault. If it is "
         "on the line, I escalate with the time, the lights and what we tried, and I tell them when they will hear back.",
         "It follows the customer’s reality, from what changed to lights to line, and checking for an area outage before "
         "blaming the customer’s equipment is the step weaker candidates forget."),
        ("qa", "The internet is connected but very slow. What do you do?",
         "I ask whether it is one device or the whole home, and whether it is all the time or at certain hours. Then I have "
         "them test next to the router and again on Wi-Fi, and I write both numbers down. If it is fast at the router and "
         "slow on Wi-Fi, it is distance, interference or too many devices, and I fix that with them. If it is slow at the "
         "router after a restart, the fault is on the line, and I escalate with both speeds, the time and what is ruled out.",
         "Two speed tests split the problem into the home and the line in under five minutes. That is the logic the client "
         "wants, and the escalation note it produces is one their operations team can act on immediately."),
        ("qa", "The connection keeps dropping every few minutes.",
         "Intermittent faults need evidence, so I ask when it drops, how long for, and whether every device drops at the "
         "same moment. If every device drops together, it is the router or the line, and I check the router’s logs and "
         "uptime. If only some drop, it is Wi-Fi or the devices themselves. Where I can’t catch it live, I ask them to note "
         "the next few drops with times, then escalate with that pattern instead of guessing.",
         "Panels love this question because guessing is tempting. Asking whether all devices drop together is the single "
         "question that tells you which half of the network to look at."),
        ("qa", "Wi-Fi works in the living room but not in the bedroom.",
         "That is almost always coverage, not the service. I check where the router sits, what walls or appliances are in "
         "the way, and which band the device is on, because the faster band travels less far. Moving the router or the "
         "device to the longer-range band often fixes it on the call. If the home is simply too big, I explain the options "
         "honestly, such as an extender or a mesh unit, without pushing a sale.",
         "It shows home-network knowledge from your Avitech installs, and the honesty about extenders signals trust, which "
         "matters for customer retention."),
        ("qa", "How do you troubleshoot a wireless connection to the customer’s premises?",
         "I look at the signal and the link quality first, because a weak or obstructed wireless link looks exactly like a "
         "slow service. I ask about anything new between the customer and the tower, like a tree or a building, and check "
         "the equipment and its settings. If the signal has dropped and the settings are right, it is an alignment or line "
         "issue, and I escalate it with the readings so a technician arrives knowing what to fix.",
         "Wireless internet is named in the job description, and you have done wireless links at Avitech and SIM links at "
         "PATH. Giving the technician the readings shows you think about the next person’s time."),
        ("qa", "The customer’s VoIP calls are choppy, but browsing seems fine.",
         "Voice is sensitive to small delays that browsing hides, so I check whether the call breaks up when someone is "
         "streaming or downloading. If it does, the link is congested and quality-of-service settings or usage are the fix. "
         "If it breaks up even on a quiet line, I test the link quality and then the phone itself, so I can tell a network "
         "fault from a faulty handset. Then I fix it or escalate with that distinction made.",
         "Separating a link problem from a phone problem is exactly the call you take at Avitech, and explaining why voice "
         "suffers first shows real understanding."),
        ("qa", "Some websites won’t load, but other apps work.",
         "When some things work and others don’t, the connection is usually fine and name lookup is the suspect. I check "
         "whether the site loads by another route, and whether other devices have the same problem. Changing the DNS on the "
         "router or device often fixes it, and I make sure it is not one site being down for everyone before changing "
         "anything.",
         "Short, technical and correct, and checking whether the site is down for everyone stops you fixing a problem that is "
         "not yours."),
        ("qa", "You get ten calls in twenty minutes from the same area. What do you do?",
         "That is a pattern, not ten separate problems. I stop troubleshooting each router and alert the operations team "
         "with the area, the number of calls and the times, so they can confirm an outage. Then every caller gets the same "
         "clear message: we know, we’re working on it, and here is when you’ll hear more. It saves the customers time and "
         "keeps the queue moving for people whose fault is different.",
         "This is one of the smartest things you can say in an ISP interview. It shows you think about the whole network and "
         "the whole queue, not only the call in front of you."),
        ("qa", "A business customer’s whole office is down during their working hours.",
         "A business outage costs them money every minute, so it goes to the top of the queue. I confirm the scope, check "
         "for a wider outage, and run the same checks quickly while they stay on the line. If it is ours, I escalate as "
         "urgent with everything we know and agree a callback time. If there is a temporary path, such as a mobile hotspot "
         "for the critical work, I suggest it so they can keep trading while we fix it.",
         "Commercial accounts are in the job description. Showing that priority depends on impact, and offering a way to keep "
         "working, reads as someone who understands business customers."),
        ("qa", "How do you approach setting up or replacing customer equipment?",
         "I set it to the standard configuration, confirm it has a live service, then test every device that matters to the "
         "customer before I leave or close the ticket. I show them the lights that matter and the restart that fixes most "
         "problems. At Avitech I install home networks and customer equipment, so I know most repeat calls come from a setup "
         "nobody explained.",
         "It shows hands-on equipment work and a habit that reduces repeat calls, which every ISP measures."),
    ]),
    ("channels", "Chapter 3: Phone, Email and Tickets", [
        ("scene", "The client moves from the fault to the channel, because half of this job is how you communicate."),
        ("qa", "Tell us about your experience supporting customers by phone, email and tickets.",
         "At Avitech I handle customers on all three, and I keep one ticket so they only tell the story once. On the phone I "
         "check while they’re still on the line. By email I reply with what I found and the next step, then come back when I "
         "said I would. At PATH it was the same discipline at about twenty tickets a week. The channel changes, but the "
         "customer should never have to chase me.",
         "One ticket, one story, and the final line is a principle the client can measure. It covers all three channels "
         "named in the job description."),
        ("qa", "Which ticketing systems have you used?",
         "Freshdesk and Zoho Desk are the queues I’ve run, plus Jira Service Management. Zendesk works on the same model: log "
         "it clearly, set the priority by impact, keep the customer updated, and record the resolution so the next person "
         "benefits. For calls I use Microsoft Teams, and Google Meet and Zoom are the same kind of tool.",
         "You name real tools, then frame the ones they use by the job they do. That reads as quick to learn, not as a gap."),
        ("qa", "What makes a good escalation note?",
         "Someone who has never spoken to the customer should be able to act on it straight away. So it states the account, "
         "the problem in one line, when it started, what I tested and the results, what I ruled out, and what I think the "
         "cause is. It also says what I promised the customer and when. If the operations team has to call the customer to "
         "ask a question, my note failed.",
         "This is crucial for a remote desk feeding a US team. The last line gives them a standard to judge you by, and it is "
         "one you clearly hold yourself to."),
        ("qa", "How do you write an email to a customer who is angry about repeated outages?",
         "I open by acknowledging the specific problem and its impact, not with a template apology. Then I say what we found, "
         "what we’re doing about it, and when they will hear from us next, in plain words and short paragraphs. I avoid "
         "blaming anyone, I never promise what I can’t control, and I make sure the next update arrives before they have to "
         "ask.",
         "Written tone matters because email is permanent. The answer shows structure, honesty about promises, and follow-up."),
        ("qa", "How do you handle a phone call, an email and a ticket all waiting at once?",
         "The live caller comes first, because they are waiting in real time. I take quick notes on the others as I go, then "
         "work the email and ticket by impact, starting with anyone who is completely without service. If something waiting "
         "will breach its time limit, I send a short holding update so nobody is left in silence.",
         "A clear rule for juggling channels, plus the holding update, which protects KPIs without cutting corners."),
    ]),
    ("customers", "Chapter 4: The Customer", [
        ("scene", "The client wants to know how you sound to a stranger who is upset at eleven at night."),
        ("qa", "How do you handle an upset customer?",
         "I let them finish, because most anger is the feeling of not being heard. I repeat back the problem and what it is "
         "costing them, then I start checking while they’re still with me. If it needs escalating, I say so plainly and give "
         "a time I’ll come back, and I come back even if I have no news yet. Customers forgive a fault far more easily than "
         "they forgive silence.",
         "The last line is the one they will remember, and the method before it is what calm, professional support sounds "
         "like."),
        ("qa", "The customer insists on a technician right now, but the procedure is remote checks first.",
         "I acknowledge that they want it fixed properly, then explain that the checks are how we make sure the technician "
         "arrives with the right equipment and the right fix. I keep it short and do them together. If the checks point to a "
         "visit, I book it with everything we found. If the customer still refuses, I note their request and escalate it "
         "rather than arguing.",
         "It respects procedure and the customer at the same time, and frames the checks as being in their interest."),
        ("qa", "How do you support a caller who is not technical at all?",
         "I describe what they can see, not what the system is doing. Instead of asking about the WAN light, I ask whether "
         "the second light from the left is green or red. I go one step at a time and confirm each one before moving on. "
         "Patience on that call is the difference between a fix in five minutes and a technician visit nobody needed.",
         "You demonstrate plain language inside the answer, and the closing line ties patience to cost, which managers like."),
        ("qa", "How do you treat residential, commercial and government accounts differently?",
         "The care is the same, but the stakes and rules differ. A home customer may be losing their evening, a business may "
         "be losing revenue, and a government account may have stricter rules about who I can speak to and what I can "
         "change. So I verify identity carefully on every account, follow the specific procedure for each type, and "
         "prioritise by impact.",
         "All three account types are in the job description. Mentioning verification and procedure for government accounts "
         "shows maturity about security."),
        ("qa", "Someone calls and asks you to change settings on an account. What do you check first?",
         "That they are authorised to make that change. I verify them against the account using the client’s identity "
         "steps before I touch anything. If they can’t pass verification, I explain kindly why I can’t make the change and "
         "what they need to do. Protecting an account is part of the service.",
         "Security awareness on a customer desk is a quiet differentiator. It shows you will not create a problem while "
         "fixing one."),
        ("qa", "The caller has a strong accent or a poor line, and you can’t understand them.",
         "I slow down, tell them honestly that the line is unclear, and repeat back what I heard so they can correct me. For "
         "account numbers or addresses I confirm them letter by letter. If the line is the problem, I offer to call back or "
         "continue by email. I never pretend I understood.",
         "On a US desk from Kenya, this question may come up. The answer is respectful and practical, and the last sentence "
         "is a mark of honesty."),
    ]),
    ("team", "Chapter 5: The US Team and the KPIs", [
        ("scene", "The client tests how you will fit into their operation."),
        ("qa", "How would you work with a US operations team when you are on a different clock?",
         "I treat every handover as if I won’t be there to explain it, because often I won’t. My tickets carry everything "
         "they need, I use the agreed channel for urgent issues, and I learn their escalation rules in the first week. At "
         "Avitech I already work tickets for clients in other markets, so writing for a team I can’t walk over to is "
         "normal for me.",
         "It answers the time-zone risk directly and links back to your international ISP work, which is the client’s main "
         "requirement."),
        ("qa", "What KPIs matter in a role like this, and how do you hit them?",
         "The one I watch most is whether the customer had to chase me. If they hear from me before they ask, response time "
         "and satisfaction look after themselves, and at PATH that habit improved our response time by about 25 percent. I "
         "also watch first-contact resolution, but I would rather take another minute and fix it properly than close a fast "
         "ticket and have them call again tomorrow.",
         "It shows you know the common KPIs, gives a real result, and makes a smart trade-off between speed and repeat calls."),
        ("qa", "The queue suddenly doubles during your shift. What do you do?",
         "I check whether it is one cause, like an outage, because then one alert and one clear message clears half the "
         "queue. If it isn’t, I prioritise by who is completely down, keep each call efficient, and send short holding "
         "updates where something will wait. I flag the spike to the operations team early rather than quietly falling "
         "behind.",
         "Pattern first, then triage, then communication upward. That is calm under pressure in practical terms."),
        ("qa", "What do you do when you don’t know the answer?",
         "I say I’ll find out, and I do. I check the knowledge base and the procedure first, then ask the right person with "
         "a clear question. I tell the customer when they’ll hear back, and I write the answer down so nobody has to look it "
         "up again.",
         "Honesty, method and documentation. A client hiring a remote contractor wants exactly that."),
    ]),
    ("remote", "Chapter 6: Working From Home on US Hours", [
        ("scene", "Every BruntWork client asks whether the remote setup will hold at three in the morning."),
        ("qa", "Describe your home work setup.",
         "I work from a quiet room with a door, on a computer with 16 GB of RAM, a wired headset with a noise-cancelling "
         "microphone, and a stable broadband line, with a second connection ready as backup. I’ve run the technical check in "
         "the night window so I know how it performs at the hours I’ll actually work.",
         "Specific and tested. Before Friday, make sure the backup line and headset are real and tested, and say exactly what "
         "you have. Do not claim a power backup you have not set up."),
        ("qa", "What happens if your power or internet goes down mid-shift?",
         "I switch to my backup connection and tell the team straight away with the time it happened, so nobody wonders "
         "where I am. If a call drops, I call the customer back or update the ticket as soon as I’m back online. Then I fix "
         "whatever failed before my next shift.",
         "The client wants to hear that you communicate first and fix second. Keep it honest about what backup you have."),
        ("qa", "Can you sustain nights and weekends?",
         "Yes. Training is 7:00 PM to 4:00 AM Kenya time, and I’ve planned my days around that window so I come to each shift "
         "rested. I understand the role is after-hours, weekends and overflow, and that is exactly the coverage I’m applying "
         "to give.",
         "Make the plan real before you say this, including how the Avitech work fits around these hours, so the answer is "
         "true and confident."),
        ("qa", "Convert the client’s hours into Kenya time.",
         "Pacific is eleven hours behind Kenya, so 8:00 AM to 5:00 PM Pacific is 7:00 PM to 4:00 AM here. Texas in winter is "
         "Central time, nine hours behind, so 8:00 AM to 5:00 PM Central is 5:00 PM to 2:00 AM here. When US clocks change in "
         "March, the gap shrinks by an hour.",
         "Knowing this instantly signals reliability, and mentioning daylight saving shows you think ahead."),
        ("qa", "How do you stay effective working alone at night with no supervisor nearby?",
         "I rely on the procedure and the notes, not on someone being in the room. I keep a short checklist for the common "
         "faults, I escalate through the agreed channel when something is beyond me, and I leave every ticket so the morning "
         "team knows exactly where it stands.",
         "Self-management is the hidden requirement of every overnight remote seat."),
    ]),
    ("hard", "Chapter 7: The Hard Questions", [
        ("scene", "Near the end, someone looks closely at the dates."),
        ("qa", "How much ISP experience do you actually have?",
         "On the ISP side itself, since October 2026 at Avitech, on a live queue that includes international clients. "
         "Before that I had three and a half years of connectivity support at PATH, where facilities called me when the link "
         "was down and I worked with the ISPs to restore it. So the ISP seat is recent, but the fault, the caller and the "
         "escalation are years old for me.",
         "Honest about recent tenure, then strong on depth. The final sentence turns the gap into a point in your favour."),
        ("qa", "Your CV shows PATH as current. Can you clarify?",
         "Yes. That CV was prepared before my dates were final. My PATH role ran from April 2023 to 30 September 2026, and I "
         "moved to Avitech Solutions in October as a Network Engineer Consultant. I’m happy to send an updated copy.",
         "Calm and direct. Offering an updated CV shows you have nothing to hide. Better still, send one before the "
         "interview."),
        ("qa", "Have you supported US customers before?",
         "Not on a US roster yet. What I bring is support for customers I never see, international clients at Avitech and "
         "field teams at PATH, and the habits that transfer: clear English, careful verification, and tickets a team in "
         "another time zone can act on. I’ve already worked out the US hours and I’m ready for them.",
         "It tells the truth, then shows why the truth is not a risk."),
        ("qa", "What is a weakness you are working on?",
         "I tend to stay with a problem because I want to solve it myself. I’ve learned to set a time limit, and once I pass "
         "it I escalate with my notes while still owning the customer update. Customers get back online sooner that way.",
         "A real weakness with a working fix that fits an escalation-based desk."),
        ("qa", "What pay rate are you expecting?",
         "I’d like the rate to come from the assessment and the role’s scope, and I’m confident we can agree a fair figure "
         "through BruntWork.",
         "BruntWork sets pay after the assessment, so the number stays with them. The portal already has USD 808 a month as "
         "your current pay. Do not go below the value of KES 105,000 a month plus medical and house allowance."),
    ]),
    ("close", "Chapter 8: Your Questions and the Close", [
        ("scene", "With a few minutes left, they ask whether you have questions."),
        ("p", "Ask two of these. Ask which issues make up most of the after-hours queue, so you can prepare for them. Ask "
              "how the operations team prefers urgent escalations to reach them overnight. Ask which KPIs they review "
              "weekly for this seat. Each one shows you are already thinking about doing the job well."),
        ("qa", "Is there anything else you’d like to add?",
         "Only that when a customer calls at night, they’re usually stuck with nobody else to turn to. I make sure they leave "
         "the call knowing what is happening and when it will be fixed. That’s how I work at Avitech, and it’s how I’d work "
         "for your customers.",
         "It ends on the human side of after-hours support, which is what the client is buying. Then thank them and stop."),
        ("p", "After the call, send the BruntWork recruiter a short thank-you the same day, mention one moment from the "
              "conversation, and confirm you remain available for the training window."),
    ]),
    ("night", "The Night Before", [
        ("p", "Read the opening, troubleshooting and hard-question chapters aloud once each. Say the introduction three "
              "times until it sounds like you talking. Run your connection, headset and backup line at the interview hour. "
              "Have the slow-internet and mass-outage answers ready, because ISP clients almost always ask them. Then stop "
              "and sleep. Tomorrow you only need to be the person who already keeps people connected."),
    ]),
]
