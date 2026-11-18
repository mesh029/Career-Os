#!/usr/bin/env python3
"""IT Assistant, Action Against Hunger Kenya, Nairobi country office and bases.
Canonical titles. No radio, satellite, or VSAT claim.
Meraki security appliances stand in for the firewall work he has done.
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
    "headline": "IT Assistant  |  Helpdesk  ·  Networks  ·  Equipment  ·  Microsoft 365",
    "metrics": [
        ("120+", "users supported"),
        ("7", "offices supported"),
        ("~20", "tickets a week"),
        ("250+", "devices on the list"),
    ],
    "summary": (
        "IT assistant with three years of ICT support in an international non-governmental organisation. "
        "I close the ticket, keep the network up, patch the workstation, and keep the equipment list honest. "
        "120+ users, 7 offices, 50+ facilities, Microsoft 365, and backups that can be restored. "
        "I am in Kisumu, I hold a driving licence, and I can work from the Nairobi office and travel to the bases."
    ),
    "skills": [
        ("Helpdesk", "Freshdesk, Zoho Desk, Jira Service Management, phone and remote support, user training, monthly notes"),
        ("Networks", "LAN/WAN, Wi-Fi, Cisco Meraki routers, switches and security appliances, DNS, DHCP, VPN, ISP faults"),
        ("Systems", "Windows 10/11, Microsoft 365, Active Directory, Entra ID, antivirus and endpoint protection, backups"),
        ("Equipment", "Asset and licence register, tagging, joiner setup, purchase requests, vendor checks"),
    ],
    "experience": [
        {"org": "PATH", "title": "Health Informatics / HMIS Officer", "dates": "Mar 2025 to Present",
         "loc": "Kenya, multi-site", "bullets": [
            "Keep Windows and Linux servers, backups, and endpoint protection current across facilities. Uptime sits around 98%.",
            "Close the fault or escalate it with what was tried. Write the monthly note of what is done, pending, and blocked.",
            "Train staff on the systems and on secure use, and check that access matches the person who still needs it.",
        ]},
        {"org": "PATH", "title": "ICT Associate", "dates": "Jan 2024 to Mar 2025",
         "loc": "Kisumu, Kenya", "bullets": [
            "First line for 120+ users across 7 offices. About 20 tickets a week in Freshdesk and Zoho Desk. Response time improved by about 25%.",
            "Set up and maintained PCs, printers, and Meraki networks: Wi-Fi, DNS, DHCP, and VPN. Reported a dead link to the provider and stayed until it returned.",
            "Kept the equipment and licence list for 250+ devices. Joiners ready on day one. Leavers lose access on the last day. Trained 80+ staff.",
        ]},
        {"org": "PATH", "title": "ICT Intern", "dates": "Apr 2023 to Dec 2023",
         "loc": "Homa Bay, Kenya", "bullets": [
            "Server room, desktop imaging, printers, VoIP, and Freshdesk tickets. Shadowed firewall rules and VLAN work, and wrote the procedure.",
        ]},
    ],
    "certs": "CCNA  |  Microsoft Azure Fundamentals (AZ-900)  |  Google IT Support  |  IBM Technical Support",
    "compact_education": True,
    "show_referees": False,
}

COVER_BODY = [
    "Dear Hiring Team,",
    "",
    "Re: IT Assistant, Kenya",
    "",
    "I am applying for the IT Assistant role. For three years at PATH, an international non-governmental organisation, I have been the person who closes the ticket, keeps the site online, and keeps the equipment list true. I support 120+ users across 7 offices and 50+ facilities. I am in Kisumu. I can work from the Nairobi office and travel to the bases. I have a driving licence.",
    "The queue is Freshdesk and Zoho Desk, about 20 tickets a week. Workstations run Windows and Microsoft 365, with antivirus, patching, and backups checked. Networks are Cisco Meraki: Wi-Fi, DNS, DHCP, VPN, and the security appliance. When a link fails I test it and call the provider. New staff are set up on day one, and the monthly note says what is done, pending, and blocked.",
    "",
    "Sincerely,",
    "Meshack Ariri",
]


if __name__ == "__main__":
    files = br.pack_files(HERE)
    br.build(cv, files["cv_docx"])
    br.build_cover(COVER_BODY, "IT Assistant", files["cover_docx"], br.CONTACT)
    pb.build_cv_pdf(cv, files["cv_pdf"], br.CONTACT)
    pb.build_cover_pdf(COVER_BODY, files["cover_pdf"], br.CONTACT, "IT Assistant")
    print("Generated:", HERE)
