#!/usr/bin/env python3
"""ISP Technical and Customer Support Specialist, BruntWork, US Pacific training hours.
Two pages. Current PATH title improvised. SIM/APN and Proxmox are facility work, not an ISP job.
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
    "headline": "ISP Technical and Customer Support  |  Connectivity  ·  Phone  ·  Tickets  ·  Escalation",
    "metrics": [
        ("120+", "users supported"),
        ("7", "offices on the network"),
        ("~98%", "uptime kept"),
        ("250+", "devices set up"),
    ],
    "summary": (
        "ISP customer support from Kisumu, ready to work from home on US hours. At Avitech Solutions, an ISP with its own "
        "network, I took the customers whose service was down, slow, or breaking up on a call. I tested the router and the "
        "wireless link, then escalated with the result. I can cover Pacific and Texas hours, including after-hours and weekends."
    ),
    "skills": [
        ("Customer support", "Phone, email, and chat. Plain steps for a caller who is not technical. Updates until the ticket is closed. English"),
        ("Connectivity", "Internet faults, Wi-Fi, LAN, DNS, DHCP, VPN, Cisco Meraki access points and security appliances, a failed link tested and passed to the ISP"),
        ("Wireless and voice", "ISP SIMs in routers, APN setup so the SIM link stands in for a cable, VoIP"),
        ("Ticketing and standards", "Freshdesk, Zoho Desk, Jira Service Management. Triage, service levels, escalation notes, the same queue model as other standard ticket tools"),
        ("Calls and accounts", "Microsoft Teams for remote support. Google Meet and Zoom are the same kind of call. Microsoft 365, Active Directory, Entra ID, MFA"),
        ("Servers", "Proxmox for servers and network controllers in one environment, Windows and Linux checks, backups"),
    ],
    "experience": [
        {"org": "PATH", "title": "Network Engineer",
         "dates": "Mar 2025 to Present", "loc": "Kenya", "bullets": [
            "Take connectivity faults from the people on site. Test the link, the router, and the Wi-Fi, then close the ticket or escalate with what was already ruled out.",
            "Put ISP-supplied SIMs in routers and set the APNs so those links stood in for cables and the facility still had a local network.",
            "Virtualised servers and network controllers on Proxmox so several servers ran in one environment, with backups and the fault written up for the next person.",
            "Remote support by phone and chat for field staff: tablets, logins, and sync, including through the close of an early-childhood programme in 2025.",
            "Keep workstations usable with updates and backups, and write the short guide a non-technical person can follow without a second call.",
            "Watch the same faults across sites. When one fix applies to the next caller, the guide and the ticket both change so the queue gets shorter.",
        ]},
        {"org": "Avitech Solutions", "title": "Network Support Engineer",
         "dates": "", "loc": "Nairobi, Kenya", "bullets": [
            "Front line for ISP customers by phone and ticket. The usual faults were a service that was down, a line that was connected but slow, and a call that broke up.",
            "Tested at the router and again on the customer's device. When the router was fine and the wireless link was not, I checked signal, distance, and how many devices were joined, then restarted the access point.",
            "On a wireless backhaul, I checked the signal and the access settings before treating it as a line fault.",
            "VoIP sat on the same connection. I separated a voice fault caused by a weak or congested link from a fault in the phone itself.",
            "Escalated to the line side only after those checks, with the time, both speed results, and whether one customer or several were affected.",
            "Updated the customer to the service standard and left a note the next engineer could finish without calling them again.",
        ]},
    ],
    "languages": "English  ·  Swahili",
    "achievements": [
        "Installed and maintained UPS units at facilities so the routers and PCs stayed up through a power cut.",
        "Cleared MFA lockouts and patched endpoints on the same queue as the connectivity tickets.",
        "Ran 15+ training sessions so staff could try the first checks on the link before they called again.",
    ],
    "certs": "Google IT Support  |  CCNA  |  Microsoft Azure Fundamentals (AZ-900)  |  IBM Technical Support",
    "compact_education": True,
    "show_referees": False,
}

COVER_TITLE = "ISP Technical and Customer Support Specialist"
COVER_BODY = [
    "Dear Hiring Team,",
    "",
    "I am applying for the ISP Technical and Customer Support Specialist role. I live in Kisumu and I can work from home on Pacific and Texas hours, including after-hours and weekends. Training at 8:00 AM to 5:00 PM Pacific is 7:00 PM to 4:00 AM in Kenya, and I can keep those hours for the first two weeks.",
    "At Avitech Solutions, an ISP in Nairobi with its own network, I was a Network Support Engineer. Customers called when the service was down, slow, or breaking up on a voice call. I tested the router and the wireless link, separated a VoIP fault from a line fault, and escalated with the speeds and the time. At PATH I do that same fault as a Network Engineer. Freshdesk and Zoho Desk are the queues. Google Meet and Zoom are the same kind of call as Microsoft Teams.",
    "Where a facility could not wait for new cable, I put ISP SIMs in the routers and set the APNs so the links behaved as a local network. I also run servers and network controllers together on Proxmox. Cisco Meraki is the Wi-Fi and the security appliance I already watch, and CCNA is the certificate behind that work.",
    "I hold a BSc in Applied Computing, Google IT Support, and CCNA. Thank you for considering my application.",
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
