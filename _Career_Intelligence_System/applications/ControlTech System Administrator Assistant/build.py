#!/usr/bin/env python3
"""System Administrator Assistant, ControlTech, Nairobi. Six-month contract.
Odoo is the GCDI HR project stated 2026-10-23. No modules, user counts, or dates invented.
No telematics console claim.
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
    "headline": "System Administrator Assistant  |  Odoo  ·  HR  ·  SQL  ·  Python",
    "metrics": [
        ("Odoo", "HR at GCDI"),
        ("SQL", "and Python"),
        ("120+", "users supported"),
        ("3 yrs", "at PATH"),
    ],
    "summary": (
        "System administrator who has run Odoo for HR at GCDI, a private community organisation, "
        "and joined it to the systems they already used. At PATH I administer accounts and access "
        "for 120+ users, write the procedure, train the person, and use SQL and Python to keep "
        "data accurate. I escalate the fault I cannot close. Ready for a six-month, Monday to "
        "Friday contract in Nairobi."
    ),
    "skills": [
        ("Odoo", "Administration, HR setup, access rights, user support, integration into existing systems, procedure notes"),
        ("Data", "SQL, Python, data accuracy checks, system integrity"),
        ("Support", "Onboarding, training, troubleshooting, testing a change before users see it, escalation"),
        ("Accounts", "Microsoft Entra ID, Active Directory, permissions, least privilege, Microsoft 365"),
    ],
    "experience": [
        {"org": "GCDI", "title": "Odoo administrator", "dates": "Project-based",
         "loc": "Community", "bullets": [
            "Administered Odoo for a private community organisation and integrated it into the systems they already used for HR.",
            "Set access rights and permissions, supported the people using it, and wrote the procedure for the HR work the system had to carry.",
        ]},
        {"org": "PATH", "title": "Health Informatics / HMIS Officer", "dates": "Mar 2025 to Present",
         "loc": "Kenya", "bullets": [
            "Keep data fit to use with SQL checks, and write the fix when a record, an access right, or a process is wrong.",
            "Document the procedure, train the user, and escalate the technical fault that needs another team.",
        ]},
        {"org": "PATH", "title": "ICT Associate", "dates": "Jan 2024 to Mar 2025",
         "loc": "Kisumu, Kenya", "bullets": [
            "Administered accounts and access for 120+ users in Microsoft Entra ID and Active Directory, including onboarding and removal of access.",
            "Trained staff, wrote the knowledge-base article, and closed support tickets in Freshdesk and Zoho Desk.",
        ]},
    ],
    "certs": "Microsoft Data Analysis  |  Microsoft Azure Fundamentals (AZ-900)  |  Google IT Support",
    "compact_education": True,
    "show_referees": False,
}

COVER_BODY = [
    "Dear Hiring Team,",
    "",
    "Re: System Administrator Assistant",
    "",
    "I am applying for the System Administrator Assistant role. I have administered Odoo for GCDI, a private community organisation, and integrated it into the systems they already used for HR: accounts, access, and the procedure staff follow. At PATH I do that same work for 120+ users, with SQL and Python keeping the data accurate. I am authorised to work in Kenya, and I can work Monday to Friday in Nairobi for the six months.",
    "I test a change before it reaches a user, I write down what the screen does, and I pass on the fault I cannot close. I want these six months with the Solutions and Insights Lead so I learn ControlTech's Odoo in full, including the fleet work that sits in that system beside the HR work I have already run.",
    "",
    "Sincerely,",
    "Meshack Ariri",
]


if __name__ == "__main__":
    files = br.pack_files(HERE)
    br.build(cv, files["cv_docx"])
    br.build_cover(COVER_BODY, "System Administrator Assistant", files["cover_docx"], br.CONTACT)
    pb.build_cv_pdf(cv, files["cv_pdf"], br.CONTACT)
    pb.build_cover_pdf(COVER_BODY, files["cover_pdf"], br.CONTACT, "System Administrator Assistant")
    print("Generated:", HERE)
