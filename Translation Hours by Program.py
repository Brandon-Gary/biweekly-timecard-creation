#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import numpy as np
import pandas as pd
import requests
import datetime

data = {
    'token': 'TOKEN HIDDEN',
    'content': 'report',
    'format': 'csv',
    'report_id': '5146',
    'csvDelimiter': '',
    'rawOrLabel': 'label',
    'rawOrLabelHeaders': 'raw',
    'exportCheckboxLabel': 'false',
    'returnFormat': 'csv'
}
r = requests.post('URL HIDDEN',data=data)
#print('HTTP Status: ' + str(r.status_code))
#print(r.text)
from io import StringIO
df = pd.read_csv(StringIO(r.text))
df['treq_datecomplete_1'] = pd.to_datetime(df['treq_datecomplete_1'])
df['treq_transtime_1'] = pd.to_timedelta(df['treq_transtime_1'] + ':00')

#Periods must be manually changed every year
periods = [
    ('05/02-05/15', '2026-05-02', '2026-05-15'),
    ('05/16-05/29', '2026-05-16', '2026-05-29'),
    ('05/30-06/12', '2026-05-30', '2026-06-12'),
    ('06/13-06/26', '2026-06-13', '2026-06-26'),
    ('06/27-07/10', '2026-06-27', '2026-07-10'),
    ('07/11-07/24', '2026-07-11', '2026-07-24'),
    ('07/25-08/07', '2026-07-25', '2026-08-07'),
    ('08/08-08/21', '2026-08-08', '2026-08-21'),
    ('08/22-09/04', '2026-08-22', '2026-09-04'),
    ('09/05-09/18', '2026-09-05', '2026-09-18'),
    ('09/19-10/02', '2026-09-19', '2026-10-02'),
    ('10/03-10/16', '2026-10-03', '2026-10-16'),
    ('10/17-10/30', '2026-10-17', '2026-10-30'),
    ('10/31-11/13', '2026-10-31', '2026-11-13'),
    ('11/14-11/27', '2026-11-14', '2026-11-27'),
    ('11/28-12/11', '2026-11-28', '2026-12-11'),
    ('12/12-12/25', '2026-12-12', '2026-12-25'),
]

results = []

for label, start, end in periods:
    period = (
        df.loc[
            (df['treq_datecomplete_1'] >= start) &
            (df['treq_datecomplete_1'] <= end),
            ['treq_finalproject_1', 'treq_transtime_1']
        ]
        .groupby('treq_finalproject_1')['treq_transtime_1'].sum().to_frame().T
    )

    period.index = [label]
    results.append(period)

final = pd.concat(results).fillna('0')
final.index.name = 'record_id'
final = final.reset_index().rename(columns={0:"project_0",1:"project_1",2:"project_2",3:"project_3",4:"project_4",5:"project_5",6:"project_6",7:"project_7",8:"project_8",9:"project_9",10:"project_10",11:"project_11",12:"project_12",13:"project_13",14:"project_14",15:"project_15",16:"project_16",17:"project_17",18:"project_18",19:"project_19",20:"project_20",21:"project_21",22:"project_22",23:"project_23",24:"project_24",25:"project_25",26:"project_26",27:"project_27",28:"project_28",29:"project_29",30:"project_30",31:"project_31",32:"project_32",33:"project_33",34:"project_34"})

data = {
    'token': 'TOKEN HIDDEN',
    'content': 'record',
    'action': 'import',
    'format': 'json',
    'type': 'flat',
    'overwriteBehavior': 'normal',
    'forceAutoNumber': 'false',
    'data': final.to_json(orient='records'),
    'returnContent': 'count',
    'returnFormat': 'json'
}
r = requests.post('URL HIDDEN',data=data)
print('HTTP Status: ' + str(r.status_code))
print(r.json())

