# Operating System Design for an Enterprise Environment

**Version 1.0 — Original Academic Writing (June 2015)**

> This writing sample contains selected excerpts from my
> 2015 graduate coursework in Modern Operating Systems.
>
> The original project was a hypothetical operating system
> design developed for an academic exercise. The architecture,
> technical recommendations, and risk mitigation strategies
> were my own proposed solutions, not documentation of an
> actual production system.
>
> Organizational references have been generalized to present
> the project as a fictional, vendor-neutral enterprise
> case study.
>
> This document represents a historical academic proposal,
> not current operating system or security guidance.

## Project Outline

### Brief Description of Enterprise

The enterprise is a hypothetical public-sector organization
responsible for administering benefits and assistance programs.

The enterprise computing environment includes:

- An online component used by field agents.
- A data warehouse to store client information.
- An eligibility rules engine.
- Virtual networking capabilities for remote employees.
- Software development environments.
- Software testing environments.
- Production environments.
- General business applications.

The enterprise must comply with applicable requirements
concerning the protection of sensitive client information.

## Operating System Processor and Core

The hypothetical system is distributed among a collection
of clustered servers running different operating systems
loosely coupled together.

If the operating system were upgraded to optimize the use
of a multi-processor, multi-core configuration, then the
entire system would benefit in the areas of:

- Performance
- Availability
- Incremental growth
- Scaling

The processors and their programs could share the work
at a more integrated level (Stallings).

To upgrade the processors and cores, all resources they
will be using should be evaluated for compatibility,
and the same vendor should be used so that hot-swapping
will not result in potential performance loss
(Siebert, 2009).

In this particular case, I think that several duplicate
machines should be purchased so that they can be configured
together, tested, documented, and distributed to backup
sites for disaster recovery purposes.

These machines should be fully operational and functioning
perfectly before the system switches over to run on them.

This should probably be done over an extended holiday
weekend to minimize disruption.

### Requirements

For security reasons, the operating system should
completely encapsulate the different areas of memory
used to store client data from the areas used to store
third-party business applications.

All test information in the development and test
environments should be clearly falsified data used
for testing purposes.

The operating system should keep the Development,
Testing, and Production environments parallel to each
other and completely isolated from each other.

The Development and Test environments should be unable
to access live Production information, and attempts
to do so should be reported.

The steps needed to “back out” a change to the system
should be clear, along with the steps needed to verify
that the system is operating correctly.

The OS should also be evaluated from time to time to
make sure that the configurations (such as the processor
scheduling algorithm choice) are optimal.

The OS should accommodate Disaster Recovery, hardware
replacement/upgrades, and future expansion.

The OS should facilitate the end-of-life cycle for
servers that have stored sensitive data.

The steps to terminate access to the system for former
employees should be clear and quick to implement, and
the OS should ensure that there are no “back door”
access points to client data.

The OS should enthusiastically support encryption and
accommodate the implementation of new encryption schemas
as they are invented and adopted by the enterprise.

## Scheduling Algorithms

There should be two clusters of machines: one to host
the Development and Test environments along with the
email server and a cloud system for hosting employees'
virtual machines.

### Virtual Desktop Environment

There will be a virtual environment so that employees
can connect remotely to their virtual desktop computers
and do regular business things like write with word
processors, create spreadsheets, and check email.

The cluster hosting these virtual environments can
also host the virtual Development and Test environments.

This cluster could be scheduled with each independently
parallel virtual processor handling user-level threads
in a Round Robin algorithm.

Independent users starting up independent processes
would benefit most from a system configured to maximize
timesharing (Tanenbaum, 2008).

A general “Load Sharing” approach would work well in
this environment.

### Development and Test Environments

The development team and the test team will have virtual
development areas and virtual test areas set up to
mimic the Production server as closely as possible,
but without live data.

One benefit of this scenario is that the Production
environment can be kept isolated from the Development
and Test environments for security reasons, but there
is a challenge in the potential for the Production
environment to have some subtle difference that might
affect performance or security.

The Development and Test environments will have
dedicated processors to handle kernel-based threads,
because the users in this environment are all working
on the same application and requests may be grouped
together.

### Production Environment

The Production environment will not be virtualized.

Security and stability are the key requirements for
this area, so multiple cores operating with a Gang
Scheduling approach may be the best answer.

Because the Production environment is a dedicated
cluster, allocating certain processors for certain
tasks (such as batch processing) is possible without
causing hang-ups to other parts of the system.

### Scheduling Strategy Summary

| Environment | Proposed scheduling approach |
| --- | --- |
| Virtual desktops | Round Robin and load sharing |
| Development and Testing | Dedicated processors and grouped requests |
| Production | Gang Scheduling and dedicated processing resources |

## OS Concurrency Mechanism

Concurrency, synchronization, and communication in
a distributed computing environment (such as the one
I am proposing) can be managed with active objects,
as described by Gullekson.

Each active object has two ports: one for receiving
messages from the operating system telling it to do
some work, and another one for telling the operating
system that the work is complete.

The active object can contain encapsulated data
and passive objects that do the actual work.

The active object also contains an encapsulated
execution thread so that the active object can
process the work in a straightforward manner until
it is complete.

Because of their object-oriented concept, an active
object (or a collection of connected active objects)
can be created specifically to handle deadlock or
resource conflict problems.

Active objects can contain both the data they need
and the execution thread.

If nothing else can access these things while the
active object is using them, then there are no
conflicts.

Also, different configurations of active objects
can be created to work together and with other
parts of the system (Gullekson).

## OS Security Risks and Mitigation Strategy

The original academic analysis identified five
areas of operating system security risk.

### Risk Assessment

| Risk | Potentially vulnerable components |
| --- | --- |
| Physical access | Field agent terminals, office desktop machines, servers |
| Malware | Email servers, desktop machines, removable media |
| Commercial operating system vulnerabilities | Desktop machines, laptops, virtual desktops |
| Authentication and authorization | User accounts, servers, remote access systems |
| Network access | Field agent terminals, office desktop machines, enterprise servers |

### Physical Access

The most critical area to protect from physical
attack is the operating system on the hard drives
of the servers that contain the databases of
client information.

The original mitigation strategy included closely
monitored access points into the building, employee
training, and cameras.

### Malware

Malicious software could be uploaded via email
attachment, USB device, floppy disk, or via
unauthorized access to the system.

Anywhere the operating system can be accessed
is a potential vulnerable area.

After the first point of defense (preventing
physical access to the operating system), malware
must be searched for and combatted with dependable,
current virus detection software.

### Commercial Operating Systems

The enterprise uses commercial operating systems
in the day-to-day operation of the business,
and these commercial operating systems are vast
programs written and maintained by fallible
human beings.

Vulnerabilities happen.

The commercial operating systems used in the
virtual desktop environments, desktop machines,
and laptops of remote users have vulnerabilities
that must be found and patched.

Otherwise, the security holes in unpatched
operating systems could be exploited to reach
the enterprise operating system as a whole.

Commercial operating system patches must be
downloaded and applied on a regular basis.

### Authentication and Authorization

User accounts created in the system should only
be allowed by the operating system to access the
areas of the enterprise needed for their specific
job role in order to accomplish work.

For example, a business analyst who writes software
requirements might need access to the development
environment, but not to the client information
in the production environment.

Although a user hired and granted access to the
enterprise is assumed benign, it is better to
give users the lowest level of access to parts
of the system required for them to accomplish work.

Restrict user authorization to the lowest level
required for them to do their work.

Track all accounts that access sensitive areas
of the enterprise.

### Network Access

A firewall can protect the operating system by
preventing access from outside and preventing
access to dangerous websites from within the system.

A firewall between the enterprise operating system
and the outside world is a good first line of
defense.

### Risk Mitigation Summary

| Risk | Proposed mitigation |
| --- | --- |
| Physical access | Access monitoring, employee training, physical security |
| Malware | Current virus detection software |
| Operating system vulnerabilities | Regular patching |
| Unauthorized access | Restricted privileges and account monitoring |
| Network threats | Firewall protection |

## Future Considerations Using Emerging Technology

The following considerations reflect the technology
landscape of the original 2015 academic proposal.

### Cloud Computing

In the future, more (if not all) of the enterprise
might be run on a cloud system owned and maintained
by a trusted third party.

Among the considerations are legal constraints
about where certain types of data can be physically
hosted.

Benefits include reduced hardware costs and reduced
effort to keep employees up-to-date on the latest
versions of software.

### Distributed Processing

The original analysis considered grid computing
as a potential means of taking advantage of
distributed processing power.

In theory, this could reduce wait times for the
information needed to process client data for
system eligibility changes and increase accuracy
within the system.

### Virtualization

Increased virtualization is another consideration.

If a cloud environment were eventually deemed
suitable for hosting sensitive client data, then
field agent tasks could be done on less expensive,
modern desktop systems or possibly on embedded
systems connected to virtual desktop systems.

### Bring Your Own Device (BYOD)

Another innovation could be the use of “bring
your own device” (BYOD) capabilities by the
field agents.

If agents could use mobile devices to register
clients for benefits, then they could go to
areas of need following a natural disaster.

The benefits of this would be faster and more
accurate capturing of data, even if the local
field office had been destroyed.

The more mobile these essential public services
are, the better.

## Historical References

Selected references from the original academic
submission include:

- Gullekson, G. *Designing for Concurrency and
  Distribution with Rational Rose RealTime.*
  Rational Software White Paper.
- Janssen, C. (n.d.). *Operating System Security
  (OS Security).* Techopedia.
- Silberschatz, A., & Galvin, P. (1999).
  *Operating System Concepts* (5th ed.).
  John Wiley & Sons.
- Siebert, E. (2009). *Selecting CPU, processors
  and memory for virtualized environments.*
- Stallings, W. (2009). *Operating Systems:
  Internals and Design Principles* (6th ed.).
  Pearson Education International.
- Strickland, J. (n.d.). *How Cloud Computing
  Works.* HowStuffWorks.
- Tanenbaum, A. (2008). *Modern Operating
  Systems* (3rd ed.). Pearson Prentice Hall.
- Winkler, V. *Cloud Computing: Data Privacy
  in the Cloud.* TechNet Magazine.
- Wepman, J. (n.d.). *Operating System Security
  Issues.* eHow.

These references are retained for historical
academic attribution. They have not been
revalidated for contemporary technical guidance.

References to commercial products and technologies
do not imply vendor affiliation or endorsement.

## Portfolio Publication Notes

This project was an academic design exercise,
not an enterprise implementation or documentation
assignment.

The proposed operating system architecture,
scheduling strategies, concurrency mechanisms,
security recommendations, and future technology
considerations were developed independently for
the purposes of the coursework.

This portfolio edition presents selected portions
of the original project in a fictional,
vendor-neutral enterprise context.

The original academic submission was independently
researched and written in 2015, without generative
AI assistance.

Portfolio preparation included AI-assisted excerpt
selection, organizational generalization, formatting,
and consolidation of selected material into
summary tables.

No contemporary technical or security corrections
have been applied to the retained recommendations
in this version.

## Version History

| Version | Date | Description |
| --- | --- | --- |
| 1.0 | December 2026 | Selected excerpts from original 2015 academic work, converted to Markdown and presented as a fictional, vendor-neutral enterprise case study. |

## Academic Context

- Author: Jill Headen
- Course: CS630 — Modern Operating Systems
- Institution: Colorado Technical University
- Degree: Master of Science in Computer Science
- Concentration: Software Engineering
- Original submission: June 21, 2015
- Instructor: Dr. Jesús Borrego
- Course grade: A-
