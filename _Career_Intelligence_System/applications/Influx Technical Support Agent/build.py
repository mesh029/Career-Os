#!/usr/bin/env python3
"""Technical Support Agent, Influx. WFH, full-time, 44 hours.
Initial investigation, ticket notes, escalation. Not the L2 GitLab-mandatory ad.
Kubernetes stays on project work, not under PATH.
Zendesk and ServiceNow are named as the same queue, not as daily tools.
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
    "headline": "Technical Support Agent  |  Tickets  ·  Logs  ·  Networks  ·  Escalation",
    "metrics": [
        ("120+", "users supported"),
        ("~20", "tickets a week"),
        ("~98%", "server uptime"),
        ("~25%", "faster response"),
    ],
    "summary": (
        "Technical support agent with three years at PATH. I take the first look at a fault on "
        "Windows, Linux, the network, or an application, write the symptom and the test, and "
        "escalate with the evidence when the procedure ends. About 20 tickets a week in Freshdesk "
        "and Zoho Desk, with Jira Service Management on the same work, for 120+ users. Server "
        "uptime sits around 98%. I work from Kisumu and can cover a full-time 44-hour week from home."
    ),
    "skills": [
        ("Troubleshooting", "Windows 10/11, Linux (Ubuntu/CentOS), servers, software applications, first checks, symptoms, logs, test results"),
        ("Networks", "IP addressing, DNS, DHCP, TCP/IP, latency, VPN, Wi-Fi, LAN/WAN, Cisco Meraki"),
        ("Tickets", "Freshdesk, Zoho Desk, Jira Service Management, ITIL, SLA, incident notes, handover, escalation, knowledge base"),
        ("Platforms", "Microsoft 365, Active Directory, Entra ID, SaaS accounts, Azure fundamentals, Kubernetes on project work (kubectl, pod logs, restarts)"),
    ],
    "experience": [
        {"org": "PATH", "title": "Health Informatics / HMIS Officer", "dates": "Mar 2025 to Present",
         "loc": "Kenya", "bullets": [
            "Investigate faults on the Windows and Linux servers that hold programme data: the symptom, the log, the test, then the written fix or a handover to the next team. Uptime sits around 98%.",
            "Document the procedure and the recovery steps. Follow the open item until it is closed or passed on with the evidence attached.",
            "Train the person who will take the next ticket, and write what is done, pending, and blocked.",
        ]},
        {"org": "PATH", "title": "ICT Associate", "dates": "Jan 2024 to Mar 2025",
         "loc": "Kisumu, Kenya", "bullets": [
            "First and second line for 120+ users across 7 offices. About 20 tickets a week in Freshdesk and Zoho Desk, with Jira Service Management on the same work. Response time improved by about 25%.",
            "Work the fault in order: the account, then the network (DNS, DHCP, TCP/IP, VPN, Wi-Fi), then the application. Record each step. Escalate when the guide stops.",
            "Imaged desktops, laptops, and servers as part of 250+ devices. Wrote the knowledge-base article and trained 80+ staff.",
        ]},
        {"org": "PATH", "title": "ICT Intern", "dates": "Apr 2023 to Dec 2023",
         "loc": "Homa Bay, Kenya", "bullets": [
            "Server room, desktop imaging, printers, and Freshdesk tickets. Shadowed Linux server provisioning and wrote the procedure.",
        ]},
        {"org": "Independent", "title": "Technical support, project-based", "dates": "2023 to Present",
         "loc": "Remote", "bullets": [
            "Remote support for small businesses on Microsoft 365, Zoho, and Google Workspace: accounts, onboarding, and the ticket note.",
            "Kubernetes on project work, not at PATH: kubectl, pod logs, restarts, scaling, and configuration.",
        ]},
    ],
    "certs": "Google IT Support  |  IBM Technical Support  |  CCNA  |  Microsoft Azure Fundamentals (AZ-900)",
    "compact_education": True,
    "show_referees": False,
}

COVER_BODY = [
    "Dear Hiring Team,",
    "",
    "Re: Technical Support Agent",
    "",
    "I am applying for the Technical Support Agent role. For three years at PATH I have been the person who takes the first look, writes down the symptom and the test, and escalates with the evidence when the procedure ends. I support 120+ users, handle about 20 tickets a week, and keep server uptime around 98%. I work from Kisumu. A full-time, 44-hour week from home fits.",
    "The queue I run is Freshdesk, Zoho Desk, and Jira Service Management. Zendesk and ServiceNow do that same job. On a fault I check the account, the network, and the application, including DNS and TCP/IP, and I read the log before I pass it on. Linux servers are part of the estate I maintain. Kubernetes I have used on project work: pod logs, restarts, and scaling. I want the training, the international clients, and the room to grow in that technical work.",
    "",
    "Sincerely,",
    "Meshack Ariri",
]


if __name__ == "__main__":
    files = br.pack_files(HERE)
    br.build(cv, files["cv_docx"])
    br.build_cover(COVER_BODY, "Technical Support Agent", files["cover_docx"], br.CONTACT)
    pb.build_cv_pdf(cv, files["cv_pdf"], br.CONTACT)
    pb.build_cover_pdf(COVER_BODY, files["cover_pdf"], br.CONTACT, "Technical Support Agent")
    print("Generated:", HERE)
