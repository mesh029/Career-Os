#!/usr/bin/env python3
"""HENNGE Global Internship Program, Full-Stack Pathway.
PATH ended February 2026. No career employer after that.
The platform is a personal project, not a job.
Framed as a graduate who needs the internship, not a mid-career hire.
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
    "headline": "Applied Computing Graduate  |  Python  ·  TypeScript  ·  Linux",
    "metrics": [
        ("Nov 2023", "BSc completed"),
        ("Feb 2026", "PATH role ended"),
        ("Own build", "APIs and a login"),
        ("Python", "SQL and Linux"),
    ],
    "summary": (
        "Applied Computing graduate seeking HENNGE's Global Internship Program, Full-Stack Pathway. "
        "I was an ICT Associate at PATH from January 2024 until February 2026, and I have had no career employer since. "
        "That role was day-to-day IT: Microsoft 365, Active Directory, and MFA. "
        "On my own I am building a small full-stack platform in Next.js, TypeScript, and MySQL. "
        "I need this internship to learn software engineering properly, with mentors, in Tokyo."
    ),
    "skills": [
        ("Languages", "Python, TypeScript, SQL, Bash"),
        ("Learning by building", "Next.js, Node.js, REST APIs, Prisma, MySQL, role-based login"),
        ("From PATH", "Microsoft 365, Active Directory, MFA, Git, GitHub"),
        ("Foundations", "Azure Fundamentals (AZ-900). Docker and AWS familiarity"),
    ],
    "experience": [
        {
            "org": "Personal project, not an employer",
            "title": "County Health Systems Operations Platform",
            "dates": "Own build",
            "loc": "Kenya",
            "bullets": [
                "Building a platform for facility reporting, IT assets, and incidents across four counties, so I can practice the full stack outside a job.",
                "Using Prisma and MySQL, with REST APIs for facilities, assets, tickets, and a simple role-based login.",
            ],
        },
        {
            "org": "PATH",
            "title": "ICT Associate",
            "dates": "Jan 2024 – Feb 2026",
            "loc": "Kisumu, Kenya",
            "bullets": [
                "Supported day-to-day IT for the program: Microsoft 365, Active Directory, MFA, and basic network care, until the role ended in February 2026.",
            ],
        },
    ],
    "certs": "Azure Fundamentals (AZ-900)  |  GitHub Professional Certificate  |  Cisco CCNA",
    "compact_education": True,
    "show_referees": False,
}

COVER_BODY = [
    "Dear HENNGE Engineering Talent Acquisition Team,",
    "",
    "Re: Global Internship Program, Full-Stack Pathway",
    "",
    "I am applying for the Full-Stack Pathway because I need this internship. My job at PATH ended in February 2026. Since then I have had no career employer. I finished a BSc in Applied Computing at KCA University in November 2023, and I am ready to come to Tokyo to train as a software engineer.",
    "The program is the reason I chose HENNGE. The weeks build a full-stack application and then move into DevOps, in English, inside a company that works on cloud access security. That matches my degree, which is cybersecurity and digital forensics, and the access control I handled at PATH through Active Directory and MFA. I want mentors who will correct how I design an API.",
    "At PATH I was the ICT Associate: Microsoft 365, accounts, and day-to-day support. That job ended in February 2026. On my own, with no employer, I am building a county platform in Next.js, TypeScript, Prisma, and MySQL, including a simple login and REST APIs. That platform is practice. It is not a job.",
    "I am asking for the chance to learn in the room. I will relocate for the program.",
    "",
    "Sincerely,",
    "Meshack Ariri",
]


if __name__ == "__main__":
    files = br.pack_files(HERE)
    br.build(cv, files["cv_docx"])
    br.build_cover(COVER_BODY, "Global Internship Program, Full-Stack Pathway", files["cover_docx"], br.CONTACT)
    pb.build_cv_pdf(cv, files["cv_pdf"], br.CONTACT)
    pb.build_cover_pdf(
        COVER_BODY,
        files["cover_pdf"],
        br.CONTACT,
        "Global Internship Program, Full-Stack Pathway",
    )
    print("Generated:", HERE)
