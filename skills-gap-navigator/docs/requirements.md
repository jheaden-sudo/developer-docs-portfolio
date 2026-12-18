# Skills Gap Navigator requirements

## Purpose

The Skills Gap Navigator helps users explore career opportunities, identify transferable skills, understand skills gaps, and make informed decisions about professional development using occupational data.

## User needs

The initial UX research identified two user archetypes:

- Proactive Job Seekers
- Established Career Explorers

The application addresses the following user needs:

- Understand how existing skills transfer to other occupations
- Identify skills required to pursue a target occupation
- Evaluate potential career transitions
- Understand the relative compensation of different occupations
- Identify ways to demonstrate professional qualifications
- Make informed decisions about professional development

## Functional requirements

### Occupation selection

| ID | Requirement |
|---|---|
| OCC-001 | Enable users to search for occupations by title |
| OCC-002 | Support searches using alternate and commonly reported job titles |
| OCC-003 | Enable users to select a current occupation |
| OCC-004 | Enable users to select a target occupation |
| OCC-005 | Support comparison with up to three target occupations |
| OCC-006 | Provide controls to add and remove occupation comparison columns |
| OCC-007 | Associate each selected occupation with its O*NET-SOC code |
| OCC-008 | Enable users to add custom skills using free-text input |

### Occupational data

| ID | Requirement |
|---|---|
| DAT-001 | Retrieve occupational data from a locally stored O*NET database |
| DAT-002 | Aggregate occupation-specific records across relevant datasets |
| DAT-003 | Organize occupational data into meaningful categories |
| DAT-004 | Provide access to individual raw JSON datasets |
| DAT-005 | Provide access to the complete raw JSON occupation profile |
| DAT-006 | Preserve source identifiers and database version information |
| DAT-007 | Preserve the original O*NET database release directory naming convention |

### Skills comparison

| ID | Requirement |
|---|---|
| CMP-001 | Display selected occupations side by side |
| CMP-002 | Identify skills shared by selected occupations |
| CMP-003 | Identify skills gaps between current and target occupations |
| CMP-004 | Identify potentially transferable skills |
| CMP-005 | Compare skill importance and proficiency requirements where comparable data is available |
| CMP-006 | Enable users to sort and filter comparison results |
| CMP-007 | Distinguish occupational requirements from an individual's demonstrated skills |

### Salary comparison

| ID | Requirement |
|---|---|
| SAL-001 | Display estimated compensation for selected occupations |
| SAL-002 | Enable side-by-side salary comparisons |
| SAL-003 | Identify the source and date of salary data |
| SAL-004 | Identify the geographic scope of salary estimates |
| SAL-005 | Indicate when salary data is unavailable |

### Professional development

| ID | Requirement |
|---|---|
| DEV-001 | Identify potential learning opportunities for addressing skills gaps |
| DEV-002 | Provide estimated time to acquire skills where reliable estimates are available |
| DEV-003 | Suggest ways to demonstrate skills through professional or portfolio evidence |
| DEV-004 | Suggest language for communicating transferable skills in career application materials |
| DEV-005 | Enable users to incorporate professional experience and credentials |
| DEV-006 | Enable users to incorporate portfolio evidence |
| DEV-007 | Support optional résumé import |

### Database management

| ID | Requirement |
|---|---|
| DBM-001 | Display the active database version and release date near the application title |
| DBM-002 | Check for newer O*NET database releases |
| DBM-003 | Notify users when a newer database release is available |
| DBM-004 | Recommend installing the latest available database release |
| DBM-005 | Provide an explanation of the benefits of updating |
| DBM-006 | Provide an Update database now control |
| DBM-007 | Download and extract new database releases |
| DBM-008 | Validate new database releases before activation |
| DBM-009 | Update the active database configuration after successful validation |
| DBM-010 | Retain previous database releases for historical comparison and rollback |
| DBM-011 | Preserve the active database if an update fails |
| DBM-012 | Display the date of the most recent update check |
| DBM-013 | Record the download date of installed database releases |
| DBM-014 | Enable users to select an installed database release |

### Historical occupational comparison

Enable users to explore how occupational requirements change over time by comparing records from different O*NET database releases.

| ID | Requirement |
|---|---|
| HIS-001 | Enable users to select an occupation for historical comparison |
| HIS-002 | Enable users to select earlier and later database releases |
| HIS-003 | Identify newly listed skills and occupational requirements |
| HIS-004 | Identify removed skills and occupational requirements |
| HIS-005 | Identify increases and decreases in comparable skill importance measurements |
| HIS-006 | Identify unchanged occupational requirements |
| HIS-007 | Distinguish occupational changes from changes in database schemas and classifications |
| HIS-008 | Identify individual assessment dates where available |
| HIS-009 | Indicate when records cannot be reliably compared across releases |

### Export

| ID | Requirement |
|---|---|
| EXP-001 | Enable users to export skills comparison results |
| EXP-002 | Enable users to export identified skills gaps |
| EXP-003 | Include occupation identifiers, source information, and database versions in exported results |

## Nonfunctional requirements

### Privacy

| ID | Requirement |
|---|---|
| PRV-001 | Provide privacy information before requesting personal information |
| PRV-002 | Enable occupational exploration without requiring personal information |
| PRV-003 | Minimize the collection, storage, and transmission of personal information |
| PRV-004 | Obtain user consent before transmitting personal information to an external service |

### Accessibility

| ID | Requirement |
|---|---|
| ACC-001 | Support keyboard navigation |
| ACC-002 | Provide accessible names for interactive controls |
| ACC-003 | Maintain sufficient color contrast |
| ACC-004 | Avoid relying exclusively on color to communicate comparison results |
| ACC-005 | Support readable layouts at different viewport sizes |

### Reliability and data integrity

| ID | Requirement |
|---|---|
| REL-001 | Handle missing occupational data without application failure |
| REL-002 | Provide meaningful error messages |
| REL-003 | Preserve original source data |
| REL-004 | Produce reproducible comparisons when using identical inputs and database releases |
| REL-005 | Distinguish unavailable data from zero-valued measurements |
| REL-006 | Avoid presenting unsupported or incomparable measurements as meaningful differences |

### Maintainability

| ID | Requirement |
|---|---|
| MNT-001 | Separate data retrieval, processing, and presentation responsibilities |
| MNT-002 | Centralize database configuration |
| MNT-003 | Maintain database version information independently of application version information |
| MNT-004 | Exclude downloaded databases, generated output, and local environment artifacts from source control |
| MNT-005 | Document significant architectural decisions and their rationale |

## Constraints

- O*NET data describes occupations rather than individual qualifications.
- Shared occupational skills do not establish individual proficiency.
- Occupational salary estimates do not guarantee individual compensation.
- Database releases may contain changes to schemas, occupational classifications, and measurement methodologies.
- A new database release does not necessarily indicate that every occupation has been reassessed.
- Historical comparisons depend on the availability and compatibility of earlier database releases.
- Professional development estimates require additional research and validation.

## Open questions

- Which data source will provide salary estimates?
- How should the application normalize and compare skill measurements?
- How should custom skills map to standardized O*NET skill identifiers?
- How frequently should the application check for database updates?
- How should the application detect and handle database schema changes?
- Which export formats should the application support?
- How should historical database storage be managed?
- How should résumé and portfolio information be processed and stored?
- Which accessibility conformance target should the application adopt?

## Requirement prioritization

Requirements will be prioritized using the MoSCoW method:

- Must have
- Should have
- Could have
- Won't have in the current release

Release assignments and implementation priorities are maintained separately in the project roadmap.
