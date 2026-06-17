# Automated Biweekly Timecard Creation using Python & REDCap

### Problem
My organization hired a contractor to complete English/Spanish translation on an as needed basis. As a contractor, their workload and hours varies each pay period. The contractor themself work remotely, so an electronic form was created for other staff members to request translation services for various documents, social media posts, etc. Once each project is completed, the contractor can submit their completed work, the date completed, and the total hours/minutes that they worked on the project. Our leadership team needed a way to aggregate the hours into a more formal timecard for each pay period. They also requested the time be broken down by unit and program for more granular bookkeeping.

### Input Data
The requestor completes the form shown in the first screenshot below. The contractor then documents their time on the form in the second screenshot below. The necessary fields to create the tiemcard are queried into a report which will ultimately be exported in the next step. A sample of this data format is contained in this repository as `sample_inpu_data.csv`.

First Form:

<img width="797" height="459" alt="image" src="https://github.com/user-attachments/assets/c0255e9d-e171-477e-877e-a7a921e29aef" />

Second Form:

<img width="797" height="671" alt="image" src="https://github.com/user-attachments/assets/e76f968e-5911-44b8-845d-e56ebc0d56c6" />

### Process
The ETL process is completed by two different python scripts. Both scripts follow the same workflow; one aggregates the time by unit within the organization, and the other aggregates time by program. These ae contained in this repository as `Translation Hours by Unit.py` & `Translation Hours by Program.py`.

#### Key Steps:
1. Pulls project data and time from REDCap using the REDCap API
2. Converts date and time fields into the datetime & timedelta datatypes.
3. Creates a series with the date range of each biweekly pay period.
4. Filters records into the appropriate "biweekly bucket".
5. Sums the time grouped by each unit/program and total time collectively.
6. Replaces null values with 0 and re-fomats schema to prepare for import.
7. Imports the transformed data into a new REDCap project which serves as the timecard.

Now that the time for each project has been filtered and aggregated into pay periods, the leadership team can easily review the timecard and update any financial bookkeeping.

*API tokens and URLs have been removed from the repository for security purposes.*

### Output Data
The CSV file `sample_output_data.csv` shows the format of the data that is uploaded after transformation. The time data is uploaded as milliseconds as a result of pandas dataframe -> JSON conversion. REDCap calculations are used to automatically convert this number to hours and minutes.

*Note: The values shown in the output sample data do not correlate to values shown on the sampl input data*

### Result
The script was setup on a department server and scheduled to run automatically every other Monday morning (in line with payroll completion). No matter how much or how little work is requested from the contractor in a given pay period this process ensures that the time documented is consistently and accurately aggregated into a timecard that is easy to read and review with no manual intervention needed. Upon completion of all approvals, a REDCap email alert is scheduled to automatically be sent to the Finance Director to process payment.

#### Example
<img width="797" height="907" alt="Timecard Example" src="https://github.com/user-attachments/assets/9d86134f-b4f9-4e7a-805a-f525d4667537" />

### Technologies Used
• Python • Pandas • REDCap • Windows Task Scheduler
