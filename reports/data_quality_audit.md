# Construction Operations: Quality & Safety Data Audit

## 1. Project Overview

This project examines construction project management data to identify patterns in overdue tasks, evaluate the completeness of task information, and investigate potential inconsistencies in recorded dates.

The analysis focuses on two datasets containing construction project forms and task records. Using Python and pandas, the datasets were examined for missing values, duplicate references, task status distributions, overdue work, and date-related discrepancies.

**Objectives:**
- Assess the completeness and consistency of project records.
- Identify patterns in overdue tasks across different task groups.
- Examine missing priority information.
- Investigate the relationships between overdue flags, target dates, and status-change dates.
- Communicate findings through visualizations and recommendations.

## 2. Dataset Overview

The analysis uses the [Construction and Project Management Example Dataset](https://www.kaggle.com/datasets/claytonmiller/construction-and-project-management-example-data), available on Kaggle.

Two CSV files were examined:

**Project Forms**
- 10,254 records
- 17 columns

**Project Tasks**
- 12,424 records
- 19 columns

Combined, the datasets contain 22,678 records.

The task dataset contains information such as task status, project association, priority, target date, status-change date, and task group.

The records contain dates between 2019–2020.

## 3. Tools and Methodology

**Tools used:**
- Python
- pandas
- Matplotlib
- Google Colab
- GitHub

The analysis involved:

1. Loading the CSV files into pandas DataFrames.
2. Reviewing dataset dimensions, column names, and data types.
3. Measuring missing values and examining duplicate records and references.
4. Investigating task status and priority distributions.
5. Calculating overdue task counts and rates by task group.
6. Examining overdue tasks by status and target month.
7. Converting date fields into datetime format and comparing recorded dates.
8. Creating visualizations to communicate the findings.

## 4. Key Findings

### 4.1 Record Identifiers and Duplicate References

Repeated reference values were identified in both datasets:

- Project Forms: 396 repeated reference occurrences.
- Project Tasks: 306 repeated reference occurrences.

However, neither dataset contained exact duplicate rows.

Further investigation showed that reference values were not globally unique across projects. A composite identifier consisting of the project identifier and reference value produced no duplicate combinations in either dataset.

**Finding:** Reference values should be interpreted within their associated projects rather than treated as globally unique identifiers.

### 4.2 Overdue Tasks by Group

A total of 858 out of 12,424 tasks were flagged as overdue, representing approximately 6.9% of all task records.

The overdue rates by task group were:

- **Quality:** 304 of 931 tasks overdue (32.65%).
- **Design Team:** 348 of 1,139 tasks overdue (30.55%).
- **Site Management:** 206 of 1,420 tasks overdue (14.51%).
- **Safety:** 0 of 8,884 tasks overdue (0%).

Quality had the highest proportion of overdue tasks, while Design Team had the highest absolute number of overdue tasks.

This demonstrates why comparing overdue rates alongside raw counts provides a more complete picture of task performance.

![Overdue Task Rate by Group](./reports/overdue_rate_by_group.png)

### 4.3 Overdue Tasks by Status

The 858 overdue tasks were distributed across five recorded statuses:

- **Open / Ongoing Works:** 485 tasks.
- **JPC Sign Off:** 178 tasks.
- **Rejected / Action Required:** 121 tasks.
- **Works Complete / Resolved:** 60 tasks.
- **JPC Inspected:** 14 tasks.

Open / Ongoing Works accounted for approximately 56.5% of all overdue tasks.

Rejected / Action Required accounted for a further 14.1%.

The presence of tasks marked Works Complete / Resolved among overdue records may indicate that some tasks were resolved after their target dates. However, the available fields do not establish when completion actually occurred.

![Overdue Tasks by Status](./reports/overdue_tasks_by_status.png)

### 4.4 Missing Priority Information

The task dataset contained 10,058 records with missing priority values, representing approximately 81.0% of all tasks.

Missing priority information varied across task groups:

- **Site Management:** 1,338 missing priorities (94.23%).
- **Design Team:** 1,002 missing priorities (87.97%).
- **Safety:** 6,963 missing priorities (78.38%).
- **Quality:** 705 missing priorities (75.73%).

Site Management had the highest missing-priority rate, while Safety had the largest absolute number of records with missing priorities.

Quality had the lowest missing-priority rate despite having the highest overdue task rate.

This indicates that missing priority information is a widespread data completeness issue rather than one isolated to a particular task group.

![Missing Priority Information by Group](./reports/missing_priority_by_group.png)

### 4.5 Overdue Tasks by Target Month

Overdue tasks were concentrated in the later months of the available reporting period.

The largest monthly counts were:

- **June 2020:** 122 overdue tasks.
- **July 2020:** 142 overdue tasks.
- **August 2020:** 246 overdue tasks.
- **September 2020:** 143 overdue tasks.

August 2020 had the highest number of overdue tasks, accounting for approximately 28.7% of the overdue records.

June through September 2020 accounted for approximately 61.9% of all overdue tasks.

These figures represent the distribution of overdue records by their recorded target month. They do not establish when tasks became overdue or how long they remained outstanding.

### 4.6 Status-Change and Target-Date Discrepancies

An additional investigation compared the `Status Changed` and `Target` fields for the 858 overdue tasks.

The date fields were converted into datetime format, and the difference between the status-change date and target date was calculated.

The comparison produced the following results:

- **Before target:** 612 tasks (71.33%).
- **After target:** 242 tasks (28.21%).
- **On target:** 4 tasks (0.47%).

A substantial proportion of tasks flagged as overdue had a recorded status-change date before their target date.

The discrepancy was concentrated in particular statuses:

- **Open / Ongoing Works:** 465 of 485 records had status-change dates before their target dates.
- **Rejected / Action Required:** 118 of 121 records had status-change dates before their target dates.
- **JPC Sign Off:** 159 of 178 records had status-change dates after their target dates.
- **Works Complete / Resolved:** 48 of 60 records had status-change dates after their target dates.

![Status-Change Dates vs. Target Dates](./reports/overdue_date_discrepancy.png)

## 5. Recommendations

Based on the analysis, the following improvements could strengthen construction project information management:

1. **Improve priority completeness:** Review why priority values are missing across all task groups and establish consistent requirements for recording them.
2. **Review overdue reporting logic:** Investigate how overdue flags are calculated and whether they accurately reflect task status and target dates.
3. **Standardize task identifiers:** Use project identifiers alongside reference values to support reliable record identification.
4. **Review workflow statuses:** Examine how statuses such as Open / Ongoing Works, Rejected / Action Required, and Works Complete / Resolved are updated and maintained.
5. **Improve data validation:** Introduce checks for missing, inconsistent, or potentially conflicting task information.

## 6. Limitations

Several limitations should be considered when interpreting the findings:

- The dataset is an example dataset containing historical records, primarily from 2019–2020.
- The analysis relies on the overdue indicators already recorded in the source data.
- The available data does not establish actual task completion dates or the precise duration that tasks remained overdue.
- No causal relationship between task group, missing priority information, and overdue status can be established from these analyses alone.

## 7. Conclusion

This audit identified several patterns and potential data-quality concerns within the construction project management datasets.

Quality and Design Team tasks had the highest overdue rates, while Open / Ongoing Works represented the largest category of overdue tasks. Missing priority information was widespread across all task groups, affecting approximately 81% of task records.

The comparison between overdue flags and recorded status-change dates also revealed a substantial discrepancy that warrants further investigation.

Overall, the analysis demonstrates how structured data review, validation, and visualization can help identify operational patterns and information-management issues within construction project records.

The findings provide a starting point for improving data completeness, consistency, and the reliability of project reporting.
