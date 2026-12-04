#!/usr/bin/env python3
"""IT Supervisor, Twyford Tile (Sunda), Kajiado factory, listed as Nairobi.
Canonical titles. Coaching and coordination, not a claim that he supervised IT staff.
No SAP, no manufacturing employer. Odoo stays GCDI HR only if mentioned in the cover.
Run: python3 build.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RESUMES = os.path.abspath(os.path.join(HERE, "..", "..", "resumes"))
sys.path.insert(0, RESUMES)
import build_resumes as br
import pdf_builder as pb

cv = {
    "headline": "IT Supervisor  |  Networks  ·  Servers  ·  Support  ·  Assets",
    "metrics": [
        ("7", "offices supported"),
        ("120+", "users supported"),
        ("~98%", "system uptime"),
        ("250+", "devices set up"),
    ],
    "summary": (
        "IT professional with three years keeping infrastructure, access, and the support queue running "
        "across offices and facilities. I decide what is fixed first, coach the person who takes the next "
        "ticket, and report what is still open. Servers, networks, backups, and the asset list stay current. "
        "I am in Kisumu and can work at the Kajiado factory."
    ),
    "skills": [
        ("Infrastructure", "Servers, PCs, printers, LAN/WAN, Wi-Fi, Cisco Meraki, DNS, DHCP, VPN, availability checks"),
        ("Support", "Freshdesk, Zoho Desk, Jira Service Management, hardware and software faults, user guidance, escalation"),
        ("Security", "Access rights, joiner and leaver steps, MFA, endpoint protection, firewall alerts, backups"),
        ("Assets", "Equipment register, software licences, vendor follow-up, purchase requests, repair coordination"),
    ],
    "experience": [
        {"org": "PATH", "title": "Health Informatics / HMIS Officer", "dates": "Mar 2025 to Present",
         "loc": "Kenya, multi-site", "bullets": [
            "Keep Windows and Linux servers and the network available across facilities: health checks, patching, backups, and account changes. Uptime sits around 98%.",
            "Set the order of the day's faults. Coach the person who takes the next ticket, and send a written note of what is done, pending, and blocked.",
            "Apply access controls, endpoint protection, and firewall checks. A leaver loses access on the last day. Escalate the incident that needs another team, with what was tried.",
        ]},
        {"org": "PATH", "title": "ICT Associate", "dates": "Jan 2024 to Mar 2025",
         "loc": "Kisumu, Kenya", "bullets": [
            "Ran first- and second-line support for 120+ users across 7 offices. About 20 tickets a week in Freshdesk and Zoho Desk. Response time improved by about 25%.",
            "Installed and maintained PCs, printers, and Meraki routers, switches, and access points. Reported a dead link to the ISP and stayed until service returned.",
            "Kept the asset and licence record, raised purchase requests, and checked contractor work before sign-off. Trained 80+ staff.",
        ]},
        {"org": "PATH", "title": "ICT Intern", "dates": "Apr 2023 to Dec 2023",
         "loc": "Homa Bay, Kenya", "bullets": [
            "Server room, desktop imaging, printers, and Freshdesk tickets. Shadowed firewall rules, VLANs, and Linux server provisioning.",
        ]},
    ],
    "certs": "CCNA  |  Microsoft Azure Fundamentals (AZ-900)  |  Google IT Support  |  IBM Technical Support",
    "compact_education": True,
    "show_referees": False,
}

COVER_BODY = [
    "Dear Hiring Team,",
    "",
    "Re: Information Technology Supervisor",
    "",
    "I am applying for the Information Technology Supervisor role. For three years at PATH I have kept the servers, the network, and the support queue running for 120+ users across 7 offices and 50+ facilities, with uptime around 98%. I am in Kisumu. I can work at the Kajiado factory.",
    "I set the order of the day's faults, coach the person who takes the next ticket, and report what is still open. Access, backups, endpoint protection, and the asset register are part of that day. I follow a vendor from the quote to the checked install. CCNA and Microsoft Azure Fundamentals sit behind the network and the accounts work.",
    "SAP sits in the same family as the business systems I already keep available: the accounts, the access, and the records an office depends on. I have administered Odoo for HR at GCDI, a private community organisation. I want the chance to run that same discipline on a factory floor, under your standards.",
    "",
    "Sincerely,",
    "Meshack Ariri",
]


if __name__ == "__main__":
    files = br.pack_files(HERE)
    br.build(cv, files["cv_docx"])
    br.build_cover(COVER_BODY, "Information Technology Supervisor", files["cover_docx"], br.CONTACT)
    pb.build_cv_pdf(cv, files["cv_pdf"], br.CONTACT)
    pb.build_cover_pdf(COVER_BODY, files["cover_pdf"], br.CONTACT, "Information Technology Supervisor")
    print("Generated:", HERE)
