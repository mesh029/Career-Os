#!/usr/bin/env python3
"""ICT Support Personnel, Mudasa Academy, Kisumu and Vihiga.
Deadline 20 Nov 2026. School devices, network, inventory. Not a teaching claim.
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
    "headline": "ICT Support  |  Computers  ·  Networks  ·  Training  ·  Inventory",
    "metrics": [
        ("250+", "devices set up"),
        ("120+", "users supported"),
        ("80+", "people trained"),
        ("7", "sites supported"),
    ],
    "summary": (
        "ICT support officer in Kisumu. I troubleshoot hardware and software on computers, printers, "
        "and learning devices, keep the network up, train people who are not ICT staff, and keep the "
        "inventory and the procurement requests current. Three years of that work across 7 offices "
        "and field sites. I can work at the Kisumu campus and travel to Vihiga."
    ),
    "skills": [
        ("Hardware and software", "Windows 10/11, PCs, laptops, tablets, phones, printers, imaging, installs, repairs"),
        ("Network", "Wi-Fi, LAN, Cisco Meraki access points, DNS, DHCP, a failed link tested and reported to the provider"),
        ("Learning tools", "Microsoft 365, Outlook, Teams, short guides, training for non-technical users"),
        ("Accounts", "Active Directory and Entra ID, joiners and leavers, MFA, Freshdesk and Zoho Desk"),
        ("Inventory", "Equipment and licence list, tagging, purchase requests, vendor quotes"),
    ],
    "experience": [
        {"org": "Health Informatics / HMIS Officer, PATH", "title": "ICT support: computers, network, training, inventory",
         "dates": "Mar 2025 to Present", "loc": "Kenya", "bullets": [
            "Troubleshoot hardware and software on workstations: Windows updates, backups, and the fault closed or written up for the next person.",
            "Train the people who use the systems, and write the short guide they can follow without calling ICT.",
            "Review software licences: remove inactive accounts and reassign unused licences instead of buying new ones.",
        ]},
        {"org": "PATH", "title": "ICT Associate",
         "dates": "Jan 2024 to Mar 2025", "loc": "Kisumu, Kenya", "bullets": [
            "First line for 120+ users across 7 offices. Hardware and software on PCs, laptops, tablets, phones, and printers. About 20 tickets a week.",
            "Microsoft 365 and Active Directory: new accounts, leavers, Outlook, and Teams. Logged the work in Freshdesk and Zoho Desk.",
            "Wi-Fi and the local network on Cisco Meraki. Tested a dead link, called the provider, and checked cabling work before sign-off.",
            "Equipment list for 250+ devices, purchase requests, and vendor quotes. Trained 80+ staff, mentored youth, and trained ICT hubs.",
            "Supported field teams on tablets, logins, and data tools, including early-childhood staff, mentors, and case workers.",
        ]},
        {"org": "PATH", "title": "ICT Intern",
         "dates": "Apr 2023 to Dec 2023", "loc": "Homa Bay, Kenya", "bullets": [
            "Computer room, desktop imaging, printers, and the local network. Logged the fault and wrote the procedure.",
            "Worked beside senior staff on firewall checks, network segments, and the server room.",
        ]},
    ],
    "certs": "Google IT Support  |  CCNA  |  Microsoft Azure Fundamentals (AZ-900)  |  IBM Technical Support",
    "compact_education": True,
    "show_referees": False,
}

COVER_BODY = [
    "Dear Hiring Manager,",
    "",
    "Re: ICT Support Personnel",
    "",
    "I am applying for the ICT Support Personnel post. I live in Kisumu. I was a pupil at the Vihiga campus years ago, and I would be glad to come back and contribute. For three years I have kept computers, printers, and networks working for 120+ users, trained 80+ people who are not ICT staff, and kept an equipment list of 250+ devices. I can work at the Kisumu campus and travel to Vihiga.",
    "I set up the machine, fix the fault in front of me, and show the teacher or the learner the step that failed. Wi-Fi, accounts, and Microsoft 365 are daily work. When a link is down I test it and call the provider. I hold a BSc in Applied Computing, a driving licence, and certificates in Google IT Support and CCNA. Copies of the certificates can follow with this letter.",
    "",
    "Yours faithfully,",
    "Meshack Ariri",
]


if __name__ == "__main__":
    files = br.pack_files(HERE)
    br.build(cv, files["cv_docx"])
    br.build_cover(COVER_BODY, "ICT Support Personnel", files["cover_docx"], br.CONTACT)
    pb.build_cv_pdf(cv, files["cv_pdf"], br.CONTACT)
    pb.build_cover_pdf(COVER_BODY, files["cover_pdf"], br.CONTACT, "ICT Support Personnel")
    print("Generated:", HERE)
