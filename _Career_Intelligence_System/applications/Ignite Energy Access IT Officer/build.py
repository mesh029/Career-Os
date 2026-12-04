#!/usr/bin/env python3
"""IT Officer, Ignite Energy Access, Nairobi. First-line support.
Email hrkenya@igniteaccess.com, subject IT Officer. Closes 27 Nov 2026.
No solar-product, pay-as-you-go app, or multi-country claim.
Call-centre line is VoIP/3CX with Freshdesk, not their product.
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
    "headline": "IT Officer  |  First line  ·  Devices  ·  Tickets  ·  Networks",
    "metrics": [
        ("120+", "users supported"),
        ("~20", "tickets a week"),
        ("250+", "devices set up"),
        ("~25%", "faster response"),
    ],
    "summary": (
        "IT officer with three years as the first line at PATH. I onboard the person, set up the PC, "
        "log the ticket, and stay on the call until the fault is closed. About 20 tickets a week in "
        "Freshdesk and Zoho Desk, for 120+ users across 7 offices. When a link is down I report it "
        "to the provider and keep the user updated. I am in Kisumu and can work in Nairobi."
    ),
    "skills": [
        ("First line", "Phone and email, Freshdesk, Zoho Desk, Jira Service Management, remote diagnosis, walking the user through the fix"),
        ("Devices", "Windows 10/11, PCs, laptops, printers, imaging, software installs, periodic updates, joiner setup"),
        ("Networks", "LAN/WAN, Wi-Fi, DNS, DHCP, VPN, Cisco Meraki, downtime reported to the ISP"),
        ("Guidance", "Training notes, setup checklists, hardware sourcing advice, Microsoft 365, Active Directory, Entra ID"),
    ],
    "experience": [
        {"org": "PATH", "title": "Health Informatics / HMIS Officer", "dates": "Mar 2025 to Present",
         "loc": "Kenya", "bullets": [
            "First stop when a system or a record fails. Check the fault, write what was found, and keep the person updated until it is closed or handed on.",
            "Review data and application updates on KenyaEMR and DHIS2 with SQL checks, and write the short note a user can follow.",
            "Keep Windows and Linux servers patched, backed up, and recoverable. Uptime sits around 98%.",
        ]},
        {"org": "PATH", "title": "ICT Associate", "dates": "Jan 2024 to Mar 2025",
         "loc": "Kisumu, Kenya", "bullets": [
            "First point of contact for 120+ users across 7 offices. Logged, updated, and closed about 20 tickets a week in Freshdesk and Zoho Desk. Response time improved by about 25%.",
            "Onboarded joiners on day one: account, PC, Microsoft 365, and the applications they needed. Removed access when they left.",
            "Installed and maintained PCs, printers, and VoIP. When a site lost connectivity I tested it, reported the outage to the ISP, and stayed with the user until service returned.",
            "Wrote training notes and setup checklists, trained 80+ staff, and advised on hardware through vendor quotes and purchase requests.",
        ]},
        {"org": "PATH", "title": "ICT Intern", "dates": "Apr 2023 to Dec 2023",
         "loc": "Homa Bay, Kenya", "bullets": [
            "Desktop imaging, printers, and Freshdesk tickets. Shadowed network installs and wrote the procedure.",
        ]},
    ],
    "certs": "Google IT Support  |  IBM Technical Support  |  CCNA  |  Microsoft Azure Fundamentals (AZ-900)",
    "compact_education": True,
    "show_referees": False,
}

COVER_BODY = [
    "Dear Hiring Team,",
    "",
    "Re: IT Officer",
    "",
    "I am applying for the IT Officer role. For three years at PATH I have been the first person a user calls. I onboard them, set up the PC, log the ticket, and walk them through the fix until it is closed. I support 120+ users and handle about 20 tickets a week. I am in Kisumu, and I can work in Nairobi.",
    "When a site loses its link I test it and report the outage to the internet provider, then keep the user updated. I install and patch the workstations, write the short guide, and advise on hardware from vendor quotes and purchase requests. Phone support sits with the ticket queue and the VoIP system I already run. Database and application checks are the SQL and KenyaEMR work I do when a screen and the record do not match.",
    "",
    "Sincerely,",
    "Meshack Ariri",
]


if __name__ == "__main__":
    files = br.pack_files(HERE)
    br.build(cv, files["cv_docx"])
    br.build_cover(COVER_BODY, "IT Officer", files["cover_docx"], br.CONTACT)
    pb.build_cv_pdf(cv, files["cv_pdf"], br.CONTACT)
    pb.build_cover_pdf(COVER_BODY, files["cover_pdf"], br.CONTACT, "IT Officer")
    print("Generated:", HERE)
