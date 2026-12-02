#!/usr/bin/env python3
"""IT Systems Officer via Mugo. Infrastructure + end-user for a fund brief.
No Africa-wide claim. No SharePoint development claim. No quarterly billing claim.
PATH officer: Health Informatics / HMIS Officer — CV angle is servers and infrastructure.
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
    "headline": "IT Systems Officer  |  Servers  ·  Network  ·  Security  ·  End-user",
    "metrics": [
        ("~98%", "server uptime kept"),
        ("120+", "users supported"),
        ("7", "offices on the network"),
        ("250+", "devices on inventory"),
    ],
    "summary": (
        "IT systems officer who owns the stack people depend on: Windows and Linux servers on Proxmox, "
        "backups that restore, patches on time, networks that stay up, and a clean asset register. "
        "At PATH as Health Informatics / HMIS Officer I held that line for 120+ users across 7 offices "
        "and 50+ sites — Active Directory, Microsoft 365 and SharePoint, Meraki, endpoint security. "
        "At Avitech Solutions I still work connectivity under pressure. Ready to run the same discipline "
        "for a fund and its related offices."
    ),
    "skills": [
        ("Servers", "Windows and Linux, Proxmox virtualisation, health checks, backups, patching, ~98% uptime"),
        ("Networks", "Install and configure LAN/WAN, Wi-Fi, DNS, DHCP, VPN, Cisco Meraki; ISP test and escalate"),
        ("Security", "Active Directory, Entra ID, MFA, endpoint protection, least privilege, timely updates"),
        ("Assets and end-user", "250+ device register, licences, hardware/software install, printers, ~20 tickets/week"),
        ("Collaboration and web", "Microsoft 365, SharePoint sites and libraries, Teams; small-business website maintenance"),
    ],
    "experience": [
        {"org": "Avitech Solutions", "title": "Network Engineer (Consultant)",
         "dates": "Oct 2026 to Present", "loc": "Remote, Kenya", "bullets": [
            "Support ISP and cloud connectivity for clients: routers, wireless, VoIP, and customer-premises equipment.",
            "Diagnose down, slow, and voice-quality faults; escalate with the test and the result; keep the ticket accurate.",
            "Install and support home and client networks so the service stays usable after the handoff.",
        ]},
        {"org": "PATH", "title": "Health Informatics / HMIS Officer",
         "dates": "Mar 2025 to 30 Sep 2026", "loc": "Kenya", "bullets": [
            "Owned the Windows and Linux servers that held programme and office systems: health checks, patching, encryption, and backups that could be restored. Uptime sat around 98%.",
            "Ran several servers and network controllers together on Proxmox so the environment stayed one place to watch, one place to recover.",
            "Installed and configured hardware, software, and networks across offices and facilities: Meraki Wi-Fi, LAN, DNS, DHCP, VPN. Tested failed ISP links and escalated with evidence.",
            "Kept the IT asset register current across a 250+ device inventory, with licence review and signed-off installs.",
            "Hardened access with Active Directory, Entra ID, MFA, and endpoint protection. Supported Microsoft 365 collaboration, including SharePoint document libraries and team sites.",
            "First line for end-user faults by phone, email, and ticket; trained staff in plain language so common fixes did not bounce back.",
        ]},
        {"org": "PATH", "title": "ICT Associate",
         "dates": "Jan 2024 to Mar 2025", "loc": "Kisumu, Kenya", "bullets": [
            "First line for 120+ users across 7 offices. About 20 tickets a week in Freshdesk and Zoho Desk. Response time improved by about 25%.",
            "Imaged and set up devices across a 250+ inventory. Raised purchase requests and vendor quotes; signed off installer work.",
            "Microsoft 365 and Active Directory for joiners and leavers, including Outlook, Teams, SharePoint access, and MFA.",
            "Maintained Meraki Wi-Fi and security appliances. Trained 80+ staff so common fixes did not need a second call.",
        ]},
        {"org": "PATH", "title": "ICT Intern",
         "dates": "Apr 2023 to Dec 2023", "loc": "Homa Bay, Kenya", "bullets": [
            "Desktops, printers, imaging, the computer room, and the local network. Logged the fault and wrote the procedure.",
            "Worked beside senior staff on firewall checks, network segments, and the server room.",
        ]},
    ],
    "certs": "CCNA  |  Microsoft Azure Fundamentals (AZ-900)  |  Google IT Support  |  IBM Technical Support",
    "compact_education": True,
    "show_referees": False,
}

COVER_TITLE = "IT Systems Officer"
COVER_BODY = [
    "Dear Mugo,",
    "",
    "Thank you for connecting me to this IT systems opportunity. I am applying for the infrastructure and end-user role in the brief.",
    "My strongest line is the servers and the stack around them. As Health Informatics / HMIS Officer at PATH I kept Windows and Linux servers patched and backed up on Proxmox at about 98% uptime, ran the networks for 120+ users across 7 offices and 50+ facilities, held the asset register, and supported Microsoft 365 including SharePoint. I install hardware and software, harden accounts, and close end-user faults without drama. At Avitech Solutions I still work connectivity under pressure.",
    "I maintain small-business websites where needed. I am ready to discuss how this fits the fund and its offices.",
    "",
    "Kind regards,",
    "Meshack Ariri",
]


if __name__ == "__main__":
    files = br.pack_files(HERE)
    br.build(cv, files["cv_docx"])
    br.build_cover(COVER_BODY, COVER_TITLE, files["cover_docx"], br.CONTACT)
    pb.build_cv_pdf(cv, files["cv_pdf"], br.CONTACT)
    pb.build_cover_pdf(COVER_BODY, files["cover_pdf"], br.CONTACT, COVER_TITLE)
    print("Generated:", HERE)
