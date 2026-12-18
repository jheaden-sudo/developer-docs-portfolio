# Skills Gap Navigator architecture

## Overview

The Skills Gap Navigator uses a locally stored occupational database to retrieve, aggregate, and compare occupational information.

The architecture separates data storage, configuration, data retrieval, processing, and presentation to support incremental development and future enhancements.

The initial implementation uses Python and static HTML. A future implementation will introduce an interactive user interface using React.

## Current architecture

```mermaid
flowchart TD
    A[O*NET JSON database] --> B[Data retrieval]
    C[Centralized configuration] --> B
    B --> D[Occupation data aggregation]
    D --> E[Structured JSON profile]
    E --> F[HTML generation]
    F --> G[Web browser]
```

The current prototype retrieves records associated with a predefined O*NET-SOC occupation code, aggregates those records into a structured JSON profile, and generates an HTML representation for inspection.

## Application components

| Component | Responsibility |
|---|---|
| `config.py` | Centralized database version and directory configuration |
| `read_occupation.py` | Initial occupation retrieval and data inspection |
| `collect_occupation.py` | Occupation-specific data retrieval and aggregation |
| `show_occupation.py` | HTML generation and browser-based presentation |
| `data/` | Locally stored O*NET database releases |
| `output/` | Generated JSON profiles and HTML files |

## Data architecture

### Source data

The application uses the downloadable O*NET JSON database as its primary source of occupational information.

Source data remains separate from application code and generated output. The application preserves the original database files without modification.

### Database versioning

Each database release is stored in its original versioned directory.

```text
data/
├── db_31_1_json/
├── db_31_2_json/
└── db_32_0_json/
```

The additional versions in this example illustrate potential future releases.

The current implementation defines the active database version in `config.py` and derives the corresponding directory path programmatically.

A future implementation will store the active database version in a persistent configuration file, allowing users to switch database releases without modifying application source code.

### Occupation identification

The application uses the O*NET-SOC code as the primary identifier for retrieving occupational records within a database release.

Occupation titles, alternate titles, and commonly reported job titles will support occupation discovery and selection.

Historical comparisons may require occupational code mappings when classifications change between database releases.

### Occupation profiles

The application aggregates occupation-specific records into a structured JSON profile.

```json
{
    "onet_version": "31.1",
    "onetsoc_code": "39-4031.00",
    "datasets": {
        "occupation_data": [],
        "abilities": [],
        "essential_skills": [],
        "transferable_skills": []
    }
}
```

This example illustrates the profile structure. The arrays represent collections of matching source records.

The profile preserves the original record contents and associates the collected data with its source database version.

### Dataset coverage

The initial prototype successfully retrieved records from 21 datasets for Morticians, Undertakers, and Funeral Arrangers (39-4031.00).

| Dataset | Records |
|---|---:|
| Abilities | 104 |
| Career interest types | 9 |
| Education | 13 |
| Essential skills | 20 |
| Job titles | 20 |
| Job zones | 1 |
| Knowledge | 66 |
| Occupation data | 1 |
| Occupation level metadata | 45 |
| Related occupations | 20 |
| Sample of reported titles | 10 |
| Software skills | 16 |
| Specific interest areas | 82 |
| Task ratings | 198 |
| Task statements | 22 |
| Tasks to DWAs | 27 |
| Training and experience | 30 |
| Transferable skills | 50 |
| Work activities | 82 |
| Work context | 338 |
| Work styles | 42 |
| **Total** | **1,196** |

Dataset availability and record counts may vary by occupation and database release.

The current retrieval process collects records containing a matching occupation code. Additional reference data may require joins using other source identifiers.

## Data flow

### Current implementation

1. Read the active database configuration.
2. Enumerate available JSON source files.
3. Identify records matching the selected O*NET-SOC code.
4. Group matching records by source dataset.
5. Generate a structured occupation profile.
6. Save the profile as JSON.
7. Generate an HTML representation.
8. Open the generated HTML file in a web browser.

### Planned implementation

```mermaid
flowchart TD
    A[Occupation search and selection] --> B[Application service]
    C[Active database configuration] --> D[Data retrieval]
    B --> D
    D --> E[Occupation profiles]
    E --> F[Comparison engine]
    F --> G[Interactive user interface]
    F --> H[Export]
```

The planned architecture introduces interactive occupation selection, reusable data retrieval functions, a comparison engine, and an interactive presentation layer.

The communication mechanism between the Python application and React interface has not yet been selected.

## Database lifecycle

### Database updates

The planned database update mechanism will check the official O*NET release source for newer database versions.

When a newer release is available, the application will recommend updating and allow the user to initiate the update.

```mermaid
flowchart TD
    A[Check for newer release] --> B{Update available?}
    B -->|No| C[Retain current database]
    B -->|Yes| D[Notify user]
    D --> E{User approves update?}
    E -->|No| C
    E -->|Yes| F[Download database]
    F --> G[Extract into staging directory]
    G --> H[Validate database]
    H --> I{Validation successful?}
    I -->|No| J[Report error and retain current database]
    I -->|Yes| K[Install versioned database]
    K --> L[Update active configuration]
    L --> M[Refresh occupational profiles]
```

The application will retain previous database releases to support rollback and historical comparison.

The update mechanism must validate archive contents, required files, and supported database structures before activating a new release.

### Data freshness

The application will distinguish the following dates:

| Date | Description |
|---|---|
| Release date | Date O*NET published the database release |
| Download date | Date the application obtained the database release |
| Last checked | Date the application most recently checked for updates |
| Assessment date | Date an individual occupational measurement was assessed or updated, where available |

The active database version and release date will appear near the application title.

Additional database metadata will be available through database settings.

## Historical comparison

The versioned database architecture supports future comparisons of occupational requirements across database releases.

Historical comparisons will identify:

- Newly listed occupational requirements
- Removed occupational requirements
- Changes in comparable skill measurements
- Unchanged occupational requirements
- Records that cannot be reliably compared

The comparison engine must account for changes in occupational classifications, skill identifiers, measurement scales, and database schemas.

A newly listed or removed record does not necessarily indicate that an occupational requirement has changed. Differences may result from changes in data collection or classification.

Historical comparisons must distinguish these conditions where sufficient source information is available.

## Architectural decision records

### ADR-001: Use a downloadable occupational database

**Status:** Implemented

**Context**

The application requires access to multiple occupational datasets and must support repeated comparisons across occupations.

**Alternatives considered**

- Retrieve occupational data through O*NET Web Services
- Retrieve information from individual O*NET OnLine pages
- Use a locally stored O*NET database release

**Decision**

Use the downloadable O*NET JSON database as the primary occupational data source.

**Rationale**

- Eliminate repeated network requests during occupational exploration
- Support offline data retrieval
- Avoid API credential dependencies
- Preserve access to complete source datasets
- Support reproducible comparisons
- Establish a foundation for historical analysis

**Consequences**

- Requires local database storage
- Requires a database update mechanism
- Requires local data processing
- Requires validation when database structures change

### ADR-002: Preserve original database release directories

**Status:** Implemented

**Context**

The application must identify the database release associated with occupational data and support future database updates.

**Decision**

Preserve the original O*NET release directory naming convention.

**Rationale**

- Maintain identifiable database releases
- Simplify database version management
- Support multiple installed releases
- Enable rollback and historical comparison

**Consequences**

- Multiple database releases may increase storage requirements.
- Database directory naming conventions must be monitored for changes.

### ADR-003: Centralize application configuration

**Status:** Implemented

**Context**

Multiple application components require access to shared database paths and version information.

**Decision**

Maintain shared configuration in `config.py` rather than defining database paths independently in each script.

**Rationale**

- Reduce duplicated configuration
- Simplify database version changes
- Improve maintainability
- Reduce inconsistencies between application components

**Consequences**

A future database update mechanism will require persistent, writable configuration separate from application source code.

### ADR-004: Preserve raw occupational data

**Status:** Implemented

**Context**

Development requires inspection of source data before defining normalized occupational models and comparison logic.

**Decision**

Preserve matching source records in generated occupation profiles and provide access to raw JSON in the prototype interface.

**Rationale**

- Support data exploration and debugging
- Preserve source identifiers and metadata
- Enable verification of transformed data
- Support future normalization and comparison development

**Consequences**

Raw profiles may contain substantial amounts of data and require additional processing before presentation to general users.

### ADR-005: Use Python for initial data processing

**Status:** Implemented

**Context**

The initial implementation requires JSON processing, file management, data aggregation, and rapid prototyping.

**Decision**

Use Python and its standard library for the initial implementation.

**Rationale**

- Native support for JSON processing
- Cross-platform file and directory management
- Minimal initial dependency requirements
- Support for incremental application development

**Consequences**

Additional dependencies may be required as the application introduces interactive services, data indexing, and more complex comparison logic.

### ADR-006: Exclude source datasets and generated output from version control

**Status:** Implemented

**Context**

Downloaded databases and generated profiles are external source data and reproducible application artifacts.

**Decision**

Exclude downloaded databases, generated output, Python caches, and local environment files from Git using `.gitignore`.

**Rationale**

- Reduce repository size
- Maintain separation between application code and external data
- Avoid committing unnecessary generated artifacts
- Reduce the risk of committing local credentials

**Consequences**

Developers must obtain the appropriate database release before running the application.

### ADR-007: Introduce an interactive React interface

**Status:** Proposed

**Context**

The application will require dynamic occupation selection, multiple comparison columns, filtering, and interactive results.

**Decision**

Use React for the planned interactive presentation layer, subject to validation during development.

**Rationale**

- Support reusable interface components
- Support dynamic comparison layouts
- Separate presentation from occupational data processing
- Support incremental interface development

**Consequences**

- Introduces additional development dependencies
- Requires an interface between Python and React
- Requires additional accessibility and interaction testing

### ADR-008: Retain historical database releases

**Status:** Proposed

**Context**

Users may benefit from understanding how occupational requirements evolve over time.

**Decision**

Retain previous database releases when installing newer versions.

**Rationale**

- Support historical occupational comparisons
- Enable reproducible analysis
- Provide a rollback mechanism
- Preserve access to earlier occupational classifications and measurements

**Consequences**

- Increases local storage requirements
- Requires cross-version compatibility handling
- Requires historical database management controls

## Future architectural considerations

- Occupation search indexing
- Standardized skill identifiers
- Skill measurement normalization
- Cross-version occupational mappings
- Database schema validation
- Python application service design
- React component architecture
- Salary data integration
- Export formats
- Automated testing
- Application performance
- Privacy-preserving résumé and portfolio processing
- Application distribution and deployment

These considerations will be evaluated as the application progresses beyond the initial prototype.