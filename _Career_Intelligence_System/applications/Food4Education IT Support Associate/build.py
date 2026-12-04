#!/usr/bin/env python3
"""IT Support Associate, Food4Education, Nairobi, fixed term, about 40% field travel.
Canonical titles. macOS is the same device work, not a claimed daily estate.
No Tap2Eat claim. No quarterly-audit count invented.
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
    "headline": "IT Support Associate  |  Devices  ·  Networks  ·  Field sites  ·  Tickets",
    "metrics": [
        ("250+", "devices set up"),
        ("120+", "users supported"),
        ("50+", "facilities visited"),
        ("7", "offices supported"),
    ],
    "summary": (
        "IT support associate with three years as the first line at PATH, across offices and facilities. "
        "I set up the device, keep the site online, log the ticket, and leave the asset list and the "
        "procedure so the next person can finish it. 250+ devices, 120+ users, 50+ facilities, 7 offices. "
        "I am in Kisumu and can be based in Nairobi, with about 40% of the time at sites."
    ),
    "skills": [
        ("Devices", "Windows 10/11, laptops, tablets, phones, printers, imaging, asset records, joiner setup, repairs"),
        ("Networks", "Routers, switches, access points, Cisco Meraki, TCP/IP, DNS, DHCP, VPN, Wi-Fi, site notes"),
        ("Support", "Freshdesk, Zoho Desk, Jira Service Management, SLA, escalation notes, knowledge base, short training"),
        ("Systems", "Windows and Linux servers, backups, patching, endpoint protection, Active Directory, Entra ID, Microsoft 365, Python"),
    ],
    "experience": [
        {"org": "PATH", "title": "Health Informatics / HMIS Officer", "dates": "Mar 2025 to Present",
         "loc": "Kenya, multi-site", "bullets": [
            "Keep the Windows and Linux servers that hold programme data: health checks, updates, backups, and account changes. Uptime sits around 98%.",
            "Patch the devices, check endpoint protection, and write the recovery steps. Escalate with what happened, what was tried, and what it looks like.",
            "Train the teams who use the systems, and write what is done, pending, and coming back.",
        ]},
        {"org": "PATH", "title": "ICT Associate", "dates": "Jan 2024 to Mar 2025",
         "loc": "Kisumu, Kenya", "bullets": [
            "First line for 120+ users across 7 offices. About 20 tickets a week in Freshdesk and Zoho Desk, with Jira Service Management on the same work. Response time improved by about 25%.",
            "Set up laptops, tablets, phones, and printers as part of 250+ devices. Kept the asset and licence record, had joiners ready on day one, and removed a leaver's access on the last day.",
            "Installed and maintained Meraki routers, switches, and access points, with DNS, DHCP, VPN, and Wi-Fi, across 50+ facilities. Scheduled the contractor, checked the work, and raised the purchase request.",
            "Wrote the knowledge-base article and the setup checklist, and trained 80+ staff so the simple fault did not wait for IT.",
        ]},
        {"org": "PATH", "title": "ICT Intern", "dates": "Apr 2023 to Dec 2023",
         "loc": "Homa Bay, Kenya", "bullets": [
            "Server room, desktop imaging, printers, and Freshdesk tickets. Shadowed Linux server provisioning and wrote the procedure.",
        ]},
    ],
    "certs": "Microsoft Azure Fundamentals (AZ-900)  |  Google IT Support  |  CCNA  |  IBM Technical Support",
    "compact_education": True,
    "show_referees": False,
}

COVER_BODY = [
    "Dear Hiring Team,",
    "",
    "Re: IT Support Associate",
    "",
    "I am applying for the IT Support Associate role. For three years at PATH I have been the person who sets up the device, keeps the site online, and closes the ticket. I have set up 250+ devices, supported 120+ users across 7 offices and 50+ facilities, and held server uptime around 98%. I am in Kisumu. I can be based in Nairobi, and about 40% of the time at sites fits the facility visits I already make. I have a driving licence.",
    "I log the request, fix what is in front of me, and escalate to the manager with what happened, what I tried, and what I think is going on. Joiners are ready on day one. Leavers lose access on the last day. The asset list stays current. Microsoft 365 is the estate I administer. Google Workspace is the same account work I have set up for small teams. macOS sits in the same device setup as the Windows laptops and tablets I image. Python is the light scripting I already use, and an AI assistant helps me draft a checklist or a short script. Anything that would run every day is reviewed before it stays.",
    "A device that does not turn on is a meal or a record that waits. I want that first-line work, under a manager who sets the standard, at kitchens and schools where the technology has to hold for the day.",
    "",
    "Sincerely,",
    "Meshack Ariri",
]


if __name__ == "__main__":
    files = br.pack_files(HERE)
    br.build(cv, files["cv_docx"])
    br.build_cover(COVER_BODY, "IT Support Associate", files["cover_docx"], br.CONTACT)
    pb.build_cv_pdf(cv, files["cv_pdf"], br.CONTACT)
    pb.build_cover_pdf(COVER_BODY, files["cover_pdf"], br.CONTACT, "IT Support Associate")
    print("Generated:", HERE)
