#!/usr/bin/env python3
"""Technical Customer Support Analyst — Cigna Nairobi (Job Id 26014672).
Consistent with the Sept 2026 Cigna pack: Service Desk / healthcare framing.
Facts per 00_Master_Resume.md. Do not claim Citrix, SCCM, ServiceNow, or Avaya.
Run: python3 "applications/Cigna Technical Customer Support Analyst/build.py"
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RESUMES = os.path.abspath(os.path.join(HERE, "..", "..", "resumes"))
sys.path.insert(0, RESUMES)
import build_resumes as br
import pdf_builder as pb

CONTACT_NAIROBI = (
    "Nairobi / Kisumu, Kenya  |  +254 741 174 779  |  aririmeshack@gmail.com  |  "
    "linkedin.com/in/meshack-ariri  |  meshreallycodes.online"
)

COVER_TITLE = "Technical Customer Support Analyst"

cv = {
"headline": "Technical Customer Support Analyst  |  Service Desk, IMAC, Active Directory  |  Healthcare IT",
"metrics": [
    ("120+", "users supported"),
    ("~98%", "uptime"),
    ("~25%", "faster incidents"),
    ("SLA", "Freshdesk / ITIL"),
],
"show_referees": False,
"compact_education": True,
"summary": ("Service Desk IT support professional with around three and a half years supporting "
    "onsite and remote users in healthcare and connectivity environments. At PATH, owned "
    "incidents and service requests for 120+ users in Freshdesk and Zoho Desk under ITIL and SLA "
    "at roughly 98% uptime; did IMAC on Windows 10/11 PCs (install, image, configure, hardware); "
    "and managed user access in Active Directory and Microsoft 365 (including mailbox / Exchange "
    "Online). Now at Avitech Solutions doing technical customer support on tickets, remote faults, "
    "and clear escalations. Hybrid-ready for Nairobi office and home rota."),
"skills": [
    ("Service Desk", "Incidents and service requests, Freshdesk, Zoho Desk, Jira Service Management, ITIL workflows, SLA, prioritise, escalate, knowledge base"),
    ("IMAC and Windows 11", "Install, move, add, change; Windows 10/11 OS and PC hardware; PXE imaging; printers; onsite and remote support"),
    ("Access and Exchange", "Active Directory, group policy, MFA, least privilege, Microsoft 365 / Office, Outlook, Exchange Online mailbox access"),
    ("Networking and patching", "LAN/WAN, DNS, DHCP, VPN, Cisco Meraki, endpoint patching, hardware faults"),
    ("Healthcare users", "Clinical and programme staff, clear English, hybrid delivery"),
],
"experience": [
    {"org": "Avitech Solutions", "title": "Network Engineer Consultant",
     "dates": "Oct 2026 to Present", "loc": "Remote, Kenya", "bullets": [
        "Provide technical customer support to remote users: down, slow, and voice-quality faults on routers, wireless links, VoIP, and customer-premises equipment.",
        "Manage incidents through the ticket queue: reproduce, test, document, and escalate with the result and the time so the next layer can act.",
        "Install and support end-user and client network gear so service stays usable after handoff.",
    ]},
    {"org": "PATH", "title": "Health Informatics / HMIS Officer",
     "dates": "Mar 2025 to 30 Sep 2026", "loc": "Kisumu/Nyamira, Kenya (Hybrid / Remote)", "bullets": [
        "Provide technical support to onsite and remote healthcare users: accounts, Windows devices, access, and service restoration, keeping critical systems above 98% uptime.",
        "Manage user access in Active Directory and Microsoft 365 (mailbox / Exchange Online, Teams, MFA) so joiners work and leavers lose access the same day.",
        "Escalate outages with reproduction notes and the layer already ruled out (identity, endpoint, network, server). Write the SOP when the same incident will return.",
    ]},
    {"org": "PATH", "title": "ICT Associate",
     "dates": "Jan 2024 to Mar 2025", "loc": "Kisumu, Kenya", "bullets": [
        "Owned the Service Desk queue for 120+ users in Freshdesk and Zoho Desk: log incidents and service requests, hit SLA, prioritise, escalate. Ticket response improved about 25%.",
        "IMAC on end-user devices: install and configure Windows 10/11 (OS and PC hardware), Microsoft 365 / Office, and peripherals; image desktops (PXE) for standard builds.",
        "Administered Active Directory (provisioning, rights, group policy) and Exchange Online / Outlook mailbox access; supported MFA and endpoint protection.",
        "Patched endpoints and diagnosed network faults (DNS, DHCP, VPN, Cisco Meraki). First call when connectivity dropped; ISP when the fault was upstream.",
    ]},
    {"org": "PATH", "title": "ICT Intern",
     "dates": "Apr 2023 to Dec 2023", "loc": "Homa Bay, Kenya", "bullets": [
        "Supported LAN/WAN, PC hardware, printers, VoIP, PXE imaging, and Freshdesk tickets under ITIL and SLA.",
    ]},
],
"certs": "AZ-900  |  CCNA  |  Google IT Support  |  IBM Technical Support  |  GitHub Professional  |  Microsoft Data Analysis",
}

COVER_BODY = [
    "Dear Hiring Team,",
    "",
    "I am applying for the Technical Customer Support Analyst role in Nairobi (Job Id 26014672). For about three and a half years I have been Service Desk and technical support: onsite and remote work for 120+ healthcare users at PATH, incidents and service requests in Freshdesk and Zoho Desk under SLA, IMAC on Windows 10/11 PCs, Active Directory and Microsoft 365 access (including Exchange Online mailboxes), networking and patching. Uptime stayed around 98%. Ticket response improved about 25%. I now do the same kind of technical customer support at Avitech Solutions.",
    "Cigna is a health insurer. I already support people who cannot wait for a vague ticket. I install and build Windows devices, unlock and provision AD, keep the queue clean, and escalate outages to the next layer with facts. I hold a BSc in Applied Computing and Microsoft Azure Fundamentals (AZ-900). I work ITIL in production.",
    "Citrix, SCCM and ServiceNow exist for jobs I already do every day: remote support, imaging and patching, and a call management system on 3CX telephony. I can be working in the Cigna consoles from week one.",
    "I will relocate for the 66% office / 34% home pattern. I can work Saturday 8 AM to 1 PM every five weeks and Monday to Friday 4 PM to midnight every four weeks, from home.",
    "Thank you.",
    "",
    "Sincerely,",
    "Meshack Ariri",
]

if __name__ == "__main__":
    files = br.pack_files(HERE)
    original = br.CONTACT
    br.CONTACT = CONTACT_NAIROBI
    br.build(cv, files["cv_docx"])
    br.build_cover(COVER_BODY, COVER_TITLE, files["cover_docx"], CONTACT_NAIROBI)
    pb.build_cv_pdf(cv, files["cv_pdf"], CONTACT_NAIROBI)
    pb.build_cover_pdf(COVER_BODY, files["cover_pdf"], CONTACT_NAIROBI, COVER_TITLE)
    br.CONTACT = original
    print("Generated:", HERE)
