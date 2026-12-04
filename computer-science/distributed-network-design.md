# Distributed Network Solution

**Version 1.0 — Original Academic Writing (August 2015)**

> This writing sample contains selected excerpts from my
> 2015 graduate coursework in Computer Networking.
>
> The original project was a hypothetical network design
> developed for an academic exercise. The architecture,
> infrastructure recommendations, traffic estimates, and
> cost projections were my own proposed solutions, not
> documentation of an actual production system.
>
> Organizational references have been generalized to
> present the project as a fictional enterprise case study.
> The original technical reasoning and historical technology
> recommendations are retained wherever possible.
>
> References to commercial products and technologies are
> included solely for academic and historical context.
> This project was independently developed and is not
> affiliated with or endorsed by any referenced vendor.
>
> This document represents a historical academic proposal,
> not current network architecture or security guidance.

## Project Outline

### Brief Description of Enterprise

The enterprise is a hypothetical public-sector organization
responsible for administering assistance programs to
eligible residents.

The organization has field offices that collect client
information and a centralized computing environment that
processes that information.

The distributed network must support:

- Field office operations
- Centralized data processing
- Client information storage
- Eligibility determination
- Remote employee access
- Software development and testing
- Production environments
- General business applications

The enterprise must also comply with applicable federal
guidelines concerning the protection of sensitive client
information.

## Distributed Network Requirements Analysis

### Six Major Areas of Functionality

#### 1. Security

The distributed network must protect client information
from the time it is gathered by the agent in the field
office, throughout its lifecycle in the system, and after
it is archived when the client no longer needs the service.

- **Capacity:** The entire system must be secure.
- **Performance:** The entire system should always be secure.

#### 2. Transparency

In the all-too-realistic event that a data breach or other
catastrophic IT event occurs, it must be demonstrable that
everything that could have been done to protect the
information was done, and done correctly.

So, the network should have monitoring capabilities.

- **Capacity:** The parts of the system that should be
  monitored include anywhere client data is stored and
  any part of the system that touches the outside world.
- **Performance:** Monitoring should happen 24/7 with a
  competent service or application.

#### 3. Disaster Recovery

Part of keeping the information safe is making sure that,
should disaster occur, the services that some residents
depend on to survive can continue uninterrupted.

The network must be robust, redundant, and capable of
being upgraded to new versions of hardware and software.

- **Capacity:** All client data should be preserved,
  along with sensitive documents on the intranet.
- **Performance:** Realistically, no system is 100%
  infallible – this one needs to have every step documented
  so that if something awful happens, there will be evidence
  to show that everything that could reasonably have been
  done has been done. This evidence should be able to
  stand up in a court of law.

#### 4. Field Office Functionality

Field office information must be able to get to the
centralized servers.

The network is a better solution than mailing in paper
forms, although that has been a solution in the past.

- **Capacity:** Current and archived client information.
- **Performance:** System use increases after natural
  disaster, among other considerations.

#### 5. Remote Access Functionality

Headquarters office workers should be able to access their
machines remotely, so the network should provide virtual
private networking capabilities.

- **Capacity:** Employees should be able to access the
  system except during regularly scheduled maintenance
  windows.
- **Performance:** VPN.

#### 6. Cost-effectiveness

Everything done in this system is funded with dollars
from taxpayers, such as myself.

Therefore, the system should be implemented and maintained
using the least expensive of the best solutions.

It should use existing hardware and software.

## Communication Protocols Analysis and Recommendations

The following recommendations reflect the original 2015
academic proposal. They have not been updated to reflect
contemporary security standards.

### Security

- **Requirement:** The entire system must be as secure
  as possible.
- **Protocol:** Use FTP with encryption to send data from
  field offices to headquarters.

### Transparency

- **Requirement:** Monitor the parts of the system anywhere
  client data is stored and any part of the system that
  touches the outside world.
- **Protocol:** TCP/IP.
- **Historical proposed solution:** Enterprise network
  monitoring software.

### Disaster Recovery

- **Requirement:** Important data should be transferred
  from the headquarters region to a co-location that is
  out of physical harm's way.
- **Protocol:** FTP of encrypted files.

### Remote Access

- **Requirement:** Workers should be able to remotely
  access their machines during times of illness or
  inclement weather.
- **Protocol:** Use a VPN with tunneling protocol.

The original proposal identified Point-to-Point Tunneling
Protocol (PPTP) as a possible technology, based on
technical documentation available at the time.

### Cost-effectiveness

The system should use the most cost-effective hardware
and software, which includes existing assets that are
yet not obsolete.

As assets are upgraded, the new assets should be
backwards-compatible, if possible.

TCP/IP should be used wherever possible rather than
something that will become obsolete and require extensive
code changes to accommodate later.

Although there are some great features available with
Systems Network Architecture (SNA), it is an older
technology and it will incur maintenance costs as
time goes on.

## Network Traffic Analysis and Recommendations

### Factors Affecting Network Traffic

The original analysis considered the following major
uses of the distributed network:

- Field agents accessing email.
- Field agents transferring client information.
- Headquarters employees performing regular business
  activities.
- Employees working remotely through VPN connections.

Network traffic was expected to vary according to
employee activity, time of day, and external events.

Any email server downtime could result in an increase
in utilization while agents explain why replies were
late because the system was down.

During times of natural disaster, the field offices
around the disaster will experience peaks.

A natural disaster bad enough to cause an increase in
client activity at field offices could very well be
bad enough to harm the network in that area.

### Recommendations

#### Field Offices

Create virtual groupings of field offices, and then
implement a scheduling algorithm (such as round-robin)
to transfer all of the data from that virtual region
before moving on to the next virtual area.

Natural disaster consideration: a "secure as possible,"
delay-tolerant system that can send the information
via cellular or satellite connections.

#### Headquarters

A fairly "typical" implementation with an emphasis
on security should suffice.

## Network Design and Architecture

### Infrastructure

The original proposed network architecture included:

- Centralized processing and client data storage.
- Regional servers supporting distributed field offices.
- Connections between regions to give routing options
  in case there is a physical disaster.
- Network monitoring capabilities.
- Remote access capabilities.
- Offsite backup and disaster recovery capabilities.

To fulfill the requirement of not bogging down the
system by sending large amounts of client data from
large regions at the same time, there will be virtual
groupings of regions.

The virtual groupings would distribute the workload
between areas with large numbers of agents and areas
with smaller numbers of agents.

## Estimated Infrastructure Costs

The original academic proposal included estimated
hardware, connectivity, and software licensing costs.

The following figures represent hypothetical academic
estimates from 2015, not actual organizational
expenditure or current market pricing.

| Category | Original estimate (USD) |
| --- | ---: |
| Centralized client data processing hardware | $42,638 |
| Additional centralized servers | $12,510 |
| Regional servers | $18,765 |
| Internet connectivity | $3,000 |
| Total infrastructure estimate | $76,913 |
| Estimated monitoring software | $44,968 |

Operating system licensing charges were not included
in the software estimate because pricing varied
between customers.

## Historical Sources

Selected sources associated with the original academic
analysis include:

- IBM product documentation and publicly available
  pricing information.
- Microsoft TechNet documentation on VPN tunneling
  protocols.
- The Network Encyclopedia.
- Techopedia, Systems Network Architecture (SNA).
- Aditya Gune, information about IBM Tivoli licensing.

These historical source descriptions are retained for
academic attribution and context. They do not imply
any vendor affiliation, participation, or endorsement.

They are not a complete reproduction of the original
bibliography and have not been revalidated.

## Portfolio Publication Notes

This project was an academic design exercise, not an
enterprise implementation or documentation assignment.

The proposed architecture, technology selections,
traffic estimates, and cost projections were developed
independently for the purposes of the coursework.

This portfolio edition presents selected portions of
the original project in a fictional, vendor-neutral
enterprise context.

The original academic submission was independently
researched and written in 2015, without generative
AI assistance.

ChatGPT assisted with selecting excerpts, generalizing
organizational and commercial product references,
and converting the material to Markdown for portfolio
publication.

No contemporary technical or security corrections
have been applied to the retained recommendations
in this version.

## Version History

| Version | Date | Description |
| --- | --- | --- |
| 1.0 | December 2026 | Selected excerpts from original 2015 academic work, converted to Markdown and presented as a fictional, vendor-neutral enterprise case study. |

## Academic Context

- Author: Jill Headen
- Course: CS635 — Computer Networking
- Institution: Colorado Technical University
- Degree: Master of Science in Computer Science
- Concentration: Software Engineering
- Original submission: August 9, 2015
- Instructor: Professor Jennifer Merritt
