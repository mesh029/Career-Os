"""Wi-fiber interview answers for Meshack Ariri. Spoken paragraph + why it works."""

OUT_NAME = "Meshack Ariri Wi-fiber Interview Prep.epub"
BOOK_ID = "urn:uuid:meshack-ariri-wifiber-2026-11"
TITLE = "Wi-fiber Interview Answers"
TITLE_LINES = [
    "Spoken answers for Meshack Ariri. November 2026.",
    "Say the shaded paragraph. The line under it is why that answer lands.",
]

CHAPTERS = [
    ("before", "Before You Speak", [
        ("p", "Each answer is one spoken paragraph. For this prep the ISP seat is past tense. "
              "Lead with the work, not the company name. Name an employer only when they ask who. "
              "Do not invent call counts per day, a home UPS, or countries you have not named."),
    ]),

    ("tech", "A. Technical Support and ISP", [
        ("qa", "1. Describe your technical support experience.",
         "I keep people online when the path to the internet breaks. Most recently I worked an ISP support desk for connectivity, routers, wireless links, VoIP, home networks and customer equipment, including tickets from international ISP support contracts. Before that I spent three and a half years supporting more than 120 users and over fifty facilities by phone and ticket. Same craft throughout: find the fault, fix what I can, escalate with clean notes, and leave the person clearer than when they called.",
         "Work first, no company parade. International ISP stays in as proof."),

        ("qa", "2. Have you worked for an ISP? Responsibilities and issues?",
         "Yes. I was Network Engineer Consultant on an ISP support desk. The usual tickets were service completely down, connected but slow, and voice calls breaking up. I tested at the router and on the customer device, fixed what was local, and escalated with the time and the results. That desk also handled ISP support contracts from outside Kenya, so the queue included international customers. Earlier, on multi-site programmes, I worked the same fault when a facility link failed and I handed it to the provider with evidence.",
         "Yes, past tense, duties first. Employer name only if they push for it: Avitech Solutions."),

        ("qa", "3. What is technical support, and Level 1 versus Level 2?",
         "Technical support is keeping the customer productive while you find why the service failed. Level 1 is first contact: identity, scope, lights, cables, restart, Wi-Fi, and a clear note. Level 2 is deeper configuration, specialised tools, or network-side work. My rule is simple: resolve what my authority allows, then escalate with enough evidence that Level 2 does not start from zero.",
         "Definition, distinction, then your operating rule. That last line is what managers hire."),

        ("qa", "4. Role of an ISP, and common connectivity problems?",
         "An ISP sells and maintains the path from the customer to the internet, over fibre, wireless or other links, and owns the support when that path fails. Most faults are power, cables, a dead modem or router, weak Wi-Fi, congestion, wrong settings, account holds, maintenance, or a wider outage. The first useful question is whether this is one home or many, because that decides if I stay on their equipment or look for a network event.",
         "Shows ISP literacy without sounding like a textbook, and ends on the scoping question that separates juniors from seniors."),
    ]),

    ("troubleshoot", "B. Troubleshooting", [
        ("qa", "5. Internet offline for two days. Walk through it.",
         "I start by owning the wait: two days without service is serious, so I acknowledge that before I ask anything. Then I verify the account and ask when it died, sudden or gradual, all devices or one, and what the lights show. I check for outage or account hold, then power, cables and a controlled restart. If the router still has no service, I escalate with lights, times and what we ruled out, and I give a real callback time. The ticket should let the next engineer finish without calling them again.",
         "Empathy first because the outage is long. Then method. Then a ticket that protects the customer."),

        ("qa", "6. One device or all devices?",
         "I have them try a second device. If only one fails, we stay on that device: Wi-Fi settings, forgotten network, adapter, IP. If everything fails, the problem is the router, the modem or the service. That one test cuts the search space in half before I touch anything advanced.",
         "Short and surgical. This is the fork every good first-line tech uses."),

        ("qa", "7. Checks on modem, router, cables, Wi-Fi and settings?",
         "I work outside in. Modem power and sync lights. Router power and whether it is passing traffic. Cables seated and undamaged. Wi-Fi: correct network, signal strength, distance, interference. Then whether the device has a valid address and working DNS. Where I can, I compare Wi-Fi against a wired test so I know if the internet itself is alive. I do not factory-reset without authority, because that creates a second outage.",
         "Order shows discipline. The wired-versus-wireless split and the reset caution both sound experienced."),

        ("qa", "8. Account, billing, equipment or wider outage?",
         "I separate the four buckets. Account and billing first: is the service active, or is there a hold. Equipment next: lights, cables, restart behaviour. Then the map: any outage or maintenance on their street or tower. If the account is clean, the kit looks healthy and there is no known outage, I package those negatives and escalate. Guessing between those four wastes the customer’s time.",
         "Naming the four causes shows structure. Escalating with negatives is a Level 1 power move."),

        ("qa", "9. A time a service went offline unexpectedly.",
         "A facility lost its link with no warning. I checked whether it was one device or the whole site, tested the router and the path, and found the cable side was dead while they still needed a local network. We put ISP SIMs in the routers, set the APNs, and the site kept working while the permanent fix was arranged. I logged every step so the next person could see what held and what was temporary.",
         "Real story, no brand label needed. Judgement under pressure."),
    ]),

    ("customers", "C. Customer Service", [
        ("qa", "10. What does excellent customer service mean in tech support?",
         "It means the customer feels looked after, not processed. They should leave knowing what is broken, what we are doing, and when they will hear from me. In tech support, excellence is a fix plus a promise kept. A repaired link with silence still feels like bad service.",
         "Memorable last line. Separates you from people who only chase close rates."),

        ("qa", "11. Angry or frustrated customer. How did you de-escalate?",
         "I let them finish. Then I named the impact in their words, not mine. I stayed on their channel while I ran the first checks, said plainly what I could fix and what needed escalation, and came back at the time I promised. Once they confirmed it worked, the heat was gone. People forgive a fault faster than they forgive being ignored.",
         "Your proven pattern. Ends on the principle panels remember."),

        ("qa", "12. Still offline and you cannot restore remotely.",
         "I stop pretending remote magic will appear. I say what we already proved, why a field or network handoff is needed, and when they will hear next. Where I can, I offer a temporary path so they are not completely stuck. Honesty with a time beats optimism with no date.",
         "Calm ownership when the fix is not yours. Temporary path shows care."),

        ("qa", "13. Cannot give the solution they want right now.",
         "I separate what I can control from what I cannot. I tell them the truth, the next useful step, and the time for the next update. I never invent a restore time to calm them, because a broken promise is worse than a hard answer. Good service is clarity under disappointment.",
         "Shows maturity about expectations. Wi-fiber cares about this."),

        ("qa", "14. Keeping customers informed during escalation.",
         "Escalation is not the end of my job. I own the update even when another team owns the fix. I tell the customer who has it, what I already tested, and when I will check again. If that time arrives with no news, I still call. Silence is what turns a ticket into a complaint.",
         "Ownership of communication is your brand."),

        ("qa", "15. Customer cannot pay full bill, service disconnected.",
         "I stay respectful and never shame them. I verify the account, explain the status in plain language, and walk the options the company actually offers, payment plans or partial restore if those exist. I do not invent discounts. If billing owns the decision, I connect them cleanly and stay with them until that handoff is clear. The goal is restoring service within policy, not arguing about money.",
         "Empathy without overstepping. Safe for a desk that is not finance."),
    ]),

    ("escalation", "D. Escalation and Judgement", [
        ("qa", "16. Issue you were not trained to resolve.",
         "I say so early, then I use the knowledge base and procedure before I guess. If it is still outside my lane, I escalate with what I tried and what I observed. I keep the customer updated myself. Not knowing is fine. Leaving them guessing is not.",
         "Honesty plus method. Managers hate silent struggle."),

        ("qa", "17. Unfamiliar issue, docs fail, supervisor unavailable.",
         "I exhaust the approved tools and notes first. Then I escalate through the agreed after-hours channel, not through hope. While I wait, I give the customer a holding update and a time. I write every step so whoever picks it up does not repeat my work. Independence means knowing the path when the boss is offline, not improvising unsafe changes.",
         "Perfect for overnight remote work with a US ops team."),

        ("qa", "18. Independent solving versus escalate.",
         "I give myself a clear window: structured checks, then decide. If the fault is local and inside my rights, I finish it. If it needs network tools, field gear or policy I do not have, I escalate with evidence. Holding a ticket to look clever only burns the customer’s clock.",
         "Time-boxed ownership. Matches your stated weakness-and-fix story."),

        ("qa", "19. Unclear instructions or a process that differed from usual.",
         "I clarify before I act. I repeat the outcome they want and ask which step is mandatory when two procedures conflict. Then I follow the client’s current process and note the ambiguity so the team can tighten it. Guessing in support creates tickets that come back twice.",
         "Shows process discipline without being rigid."),
    ]),

    ("volume", "E. Volume, Priorities and KPIs", [
        ("qa", "20. High-volume: calls, new tickets, old tickets, escalations.",
         "Live callers come first. Completely down comes next. Then anything close to its time limit. Short holding updates protect the queue when something must wait. If many calls share one area, I treat it as a pattern and alert operations instead of troubleshooting ten routers one by one.",
         "Triage rule plus the mass-outage insight. Very ISP."),

        ("qa", "21. Highest calls in an eight-hour shift?",
         "I have not run a pure inbound call-centre count, so I will not invent a peak number. What I can say is that I carried about twenty tickets a week by phone and queue, and on the ISP desk that mixed live calls with tickets under the same rule: whoever is completely stopped goes first, and quality means a note the next person can trust. Volume without that note is just noise.",
         "Honest. No fake peak. Quality over a vanity number."),

        ("qa", "22. Prioritise under pressure with limited supervision.",
         "Impact and deadline decide, not who shouts. A business with no service beats a single slow device. I communicate times to everyone waiting, escalate early when the spike is bigger than one person, and leave tickets current so the next shift inherits a clean queue.",
         "Self-management for overnight contractor work."),

        ("qa", "23. Performance targets or service metrics?",
         "Yes. I watch whether the customer had to chase me. If they hear from me first, response time and satisfaction move together. That habit improved response time by about 25 percent on a desk I ran. I also care about first-contact fixes, but not at the cost of a repeat call tomorrow.",
         "Real metric, real result, smart trade-off."),

        ("qa", "24. A time you fell short of a target. What changed?",
         "There were weeks where tickets aged because I stayed too long on one hard fault. I started time-boxing deeper checks and escalating sooner with better notes. The queue moved, and customers got updates faster. Falling short taught me that ownership includes knowing when to hand the ball on.",
         "Weakness turned into process. No drama."),
    ]),

    ("fit", "F. Strengths and Fit", [
        ("qa", "25. Greatest strengths, and an area you are improving?",
         "My strengths are calm under heat, plain-language troubleshooting, and notes another engineer can finish. The area I keep sharpening is escalating earlier when the fix is clearly outside my tools, while still owning the customer update. That balance gets people online sooner.",
         "Strengths map to Wi-fiber. Improvement serves their escalation model."),

        ("qa", "26. A contribution that helped your team.",
         "I tightened how tickets were written: the fault, the tests, the result, and the promise made to the customer. Handovers stopped asking people to retell the story, and escalations landed cleaner. Small discipline, big queue effect.",
         "Concrete, transferable, no fake dashboards."),

        ("qa", "27. Why would a previous employer hire you again?",
         "Because I show up, I keep my times, and I leave the queue better than I found it. I treat procedures as protection for the customer, not as bureaucracy. That is the kind of person teams want back.",
         "Short and adult. No flattery."),

        ("qa", "28. What makes you stand out for this team?",
         "I have already done ISP support for customers I never meet, including international tickets, and I already speak the language of escalation to a remote operations team. Add three and a half years of phone-and-ticket discipline before that, and you get someone who can cover your after-hours queue without learning what a customer sounds like under pressure.",
         "Capability over logos. International ISP and remote ops in one breath."),
    ]),

    ("schedule", "G. Hours and Remote Setup", [
        ("qa", "29. Comfortable with US time zones?",
         "Yes. Pacific is eleven hours behind Kenya, so 8:00 AM to 5:00 PM Pacific is 7:00 PM to 4:00 AM here. Texas Central is nine hours behind. I schedule callbacks in the customer’s local time, not mine.",
         "Instant conversion signals reliability."),

        ("qa", "30. Evenings, overnight, weekends, seven-day coverage?",
         "Yes. I applied knowing this seat is after-hours, weekends and overflow. I can keep the training window and the agreed roster once it is set. Coverage only works if it is consistent, so I treat the roster as a promise.",
         "Enthusiasm without sounding reckless."),

        ("qa", "31. Location, time zone, availability, commitments?",
         "I am in Kisumu, Kenya, East Africa Time, UTC+3. I am available for West Coast and Texas coverage, including overnight where required. I will confirm the exact roster with you and plan around it so shifts are covered cleanly.",
         "Clear and practical. Adjust if you have a real fixed commitment."),

        ("qa", "32. Planned vacation in the next three to six months?",
         "I do not have extended leave planned that would break coverage. If anything comes up, I would raise it early through the proper channel so the roster stays solid.",
         "Only say this if it is true. Change it if you have travel booked."),

        ("qa", "33. Backup internet if primary fails?",
         "Yes. I run a stable primary line and a mobile-data backup I have tested. If the main path drops mid-shift, I switch, tell the team immediately, and reconnect any customer I lost. Coverage continuity matters more than a perfect excuse.",
         "Only if the backup is real and tested. Do not claim a home UPS you do not have."),
    ]),

    ("personal", "H. Personal", [
        ("qa", "34. Yourself outside work?",
         "I am the person who likes systems that stay up and people who feel looked after. Outside work I spend time with family and friends, keep learning tech, and stay active enough that night shifts do not wreck me. That balance is how I stay useful on a queue.",
         "Human without oversharing. Links rest to shift readiness."),
    ]),

    ("terms", "Quick Terms If They Probe", [
        ("p", "Modem: talks to the ISP. Router: shares that path to devices, often over Wi-Fi. LAN is inside the home. WAN is the path out. IP is the device address. DHCP hands out addresses. DNS turns names into addresses. Latency is delay. Packet loss is missing data. Bandwidth is capacity. Outage is a break affecting one site or many. Escalation is handing a case up with evidence."),
        ("p", "Night-before focus: questions 5, 7, 8, 11, 12, 18, 20, 23, 28, 30 and 33. Those decide this hire."),
    ]),
]
