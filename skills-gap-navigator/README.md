# Skills Gap Navigator

The Skills Gap Navigator is a career exploration tool that helps people identify transferable skills, discover skills gaps, and plan career transitions using occupational data from [O*NET](https://www.onetonline.org/).

## Research and design

I developed the Skills Gap Navigator concept as part of a collaborative user experience (UX) research and design project in the University of Washington's Certificate in UX & Visual Interface Design program.

Our team applied design thinking methodologies throughout the research and design process, including:

- 16 discovery interviews
- Competitive analysis
- Development of two user archetypes
- Problem definition and ideation
- Concept development and prototyping
- Concept testing with six participants

All six concept-testing participants expressed interest in using the Skills Gap Navigator. One participant indicated that adoption would depend on the tool's ability to incorporate professional experience, credentials, and portfolio evidence. Four participants selected or jointly selected the Skills Gap Navigator as their preferred concept.

## Project status

UX research and concept testing are complete. Application development is in progress.

### Implemented functionality

- Local integration of the O*NET 31.1 JSON database
- Versioned database directory structure
- Centralized application configuration
- Occupational data retrieval by O*NET-SOC code
- Aggregation of occupation-specific records across multiple datasets
- Generation of structured JSON occupation profiles
- Browser-based occupational profile display
- Expandable dataset sections and raw JSON inspection

### Minimum viable product

The initial release will support the following functionality:

- Current and target occupation selection
- Side-by-side occupational skills comparison
- Identification of transferable skills
- Identification of skills gaps
- Comparison of estimated salaries

### Planned enhancements

- Comparison of multiple target occupations
- Occupation search with alternate job titles
- Recommended learning opportunities
- Estimated time to acquire skills
- Professional experience, credential, and portfolio integration
- Exportable skills gap analysis
- Database update detection and installation
- Historical comparison of occupational requirements across database releases

## Design principles

- **Privacy:** Minimize the collection and transmission of personal information.
- **Transparency:** Identify the source, version, and release date of occupational data.
- **Accessibility:** Present complex occupational data in an accessible, understandable interface.
- **User autonomy:** Enable users to explore career options without prescribing a specific career path.
- **Reproducibility:** Associate occupational comparisons with identifiable database releases.
- **Data freshness:** Help users identify and obtain updated occupational data.

## Technical approach

The application uses a locally stored, versioned O*NET database rather than making individual requests to an external service for each occupation.

This approach provides the following benefits:

- Reduced dependence on external service availability
- No API credentials required for local data retrieval
- Offline development and occupational data exploration
- Reproducible comparisons using specific database releases
- Support for future longitudinal analysis
- Reduced network traffic to O*NET services

Database updates will require downloading and validating new releases. Historical comparisons will also require accounting for changes in occupational classifications, measurement scales, and database schemas.

### Technology stack

| Technology | Purpose | Status |
|---|---|---|
| Python | Data retrieval, processing, and aggregation | In use |
| JSON | Source data and structured occupation profiles | In use |
| HTML and CSS | Browser-based prototype | In use |
| Git | Version control | In use |
| Ruff | Python linting and formatting | Development tooling |
| React | Interactive user interface | Planned |

### Project structure

```text
skills-gap-navigator/
├── data/
│   └── db_31_1_json/
├── output/
│   ├── occupation.json
│   └── occupation.html
├── config.py
├── collect_occupation.py
├── read_occupation.py
├── show_occupation.py
└── README.md
```

The application preserves the original O*NET release directory naming convention to support database version identification and future updates.

## Run the prototype

With Python installed and the O*NET JSON database extracted into the configured data directory, run the following commands from the project root:

```shell
python collect_occupation.py
python show_occupation.py
```

The first script collects occupation-specific records and generates a structured JSON profile. The second script generates an HTML representation of the profile and opens it in the default web browser.

The current prototype uses a predefined occupation code for testing.

## Data sources

- [O*NET Resource Center](https://www.onetcenter.org/): Database downloads, documentation, and research
- [O*NET OnLine](https://www.onetonline.org/): Occupational profiles and reference information
- [O*NET database releases](https://www.onetcenter.org/db_releases.html): Historical database releases

### Database version

The current prototype uses O*NET database version 31.1.

Occupational data is provided by the U.S. Department of Labor, Employment and Training Administration. The O*NET database is available under the [Creative Commons Attribution 4.0 International license](https://creativecommons.org/licenses/by/4.0/).

Additional data sources for salary estimates have not yet been selected.

## Areas of expertise

- UX research and design
- Information architecture
- Interaction design
- Content design
- Software engineering
- Data architecture
- Occupational data integration
- Technical documentation
