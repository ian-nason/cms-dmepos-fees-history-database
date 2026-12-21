# cms-dmepos-fees-history data dictionary

Source: [CMS DMEPOS Fee Schedule](https://www.cms.gov/medicare/payment/fee-schedules/dmepos-fee-schedule) - pinned 2026-11-29 official inventory (107 edition pages / 125 downloads; 121 pre-2026 archives).
All fee values are original CMS strings (US dollars where the source column is a fee); nothing is cast, rounded or rescaled. Grid and long formats overlap by design; rates are not additive and do not establish individual coverage.
The view `fees_long` unions every long-record table into one normalized table with explicit keys (year, hcpcs, modifier, second_modifier, jurisdiction, state, fee fields); fields absent from an era's layout are NULL.
2026/2027 current products are separate live datasets: cms-dmepos-fees-2026 and cms-dmepos-fees-2027.

## _source_rows

Rows: 1,411,903

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| archive | VARCHAR | 0.0% | 007c3f301d73 |  |
| member | VARCHAR | 0.0% | 99GAPCHG.CSV |  |
| source_row | INTEGER | 0.0% | 1 |  |
| classification | VARCHAR | 0.0% | blank |  |
| cells_json | VARCHAR | 0.0% | ["           Note:  the CBA labels are the short CBA names.  Please refer to ... |  |

## fees_2010_dme_fee_schedule_v2_55ae42ea7378_2

2010 DME Fee Schedule  V2 / DMEPUF Jul 2010 V2 6-18-10_508.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,990

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | 2010 DME Fee Schedule  V2 | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPUF Jul 2010 V2 6-18-10_508.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_2010_dme_fee_schedule_v2_55aef6530b2a_1

2010 DME Fee Schedule  V2 / pen10puf_508.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.54 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | 2010 DME Fee Schedule  V2 | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen10puf_508.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d01jan_c_zip_21dcaffbe930_6

d01Jan_c.zip / d01stJan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,215

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| blank_column_62 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d01Jan_c.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d01stJan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d01july_c_zip_26e6eff3d797_5

d01July_c.zip / d01stJuly.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,215

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% |  |  |
| Description | VARCHAR | 0.0% |  |  |
| blank_column_62 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d01July_c.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d01stJuly.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d02jan_a_zip_02aed93a542a_1

d02Jan_a.zip / pen02puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.51 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Enter feed supkit syr by day |  |
| source_edition | VARCHAR | 0.0% | d02Jan_a.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen02puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d02jan_a_zip_02aed93a542a_7

d02Jan_a.zip / d02_Jan_1217.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,114

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 22 nf deep cycl acid battery |  |
| blank_column_62 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d02Jan_a.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d02_Jan_1217.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d02jan_c_zip_c53ecd37f74c_2

d02Jan_c.zip / pen02puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.51 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Enter feed supkit syr by day |  |
| source_edition | VARCHAR | 0.0% | d02Jan_c.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen02puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d02jan_c_zip_c53ecd37f74c_7

d02Jan_c.zip / d02_jan_0617.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,132

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d02Jan_c.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d02_jan_0617.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d02jan_d_zip_46a7e67ecabe_3

d02Jan_d.zip / d02_jan_0912.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,137

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d02Jan_d.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d02_jan_0912.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d02jan_d_zip_46a7e67ecabe_8

d02Jan_d.zip / pen02puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.51 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Enter feed supkit syr by day |  |
| source_edition | VARCHAR | 0.0% | d02Jan_d.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen02puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d03_jan_b_zip_d0da54d07b5d_2

d03_Jan_b.zip / d03_Jan_b.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,336

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d03_Jan_b.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d03_Jan_b.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d03_jan_b_zip_d0da54d07b5d_7

d03_Jan_b.zip / pen03puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 46

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.52 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Enter feed supkit syr by day |  |
| source_edition | VARCHAR | 0.0% | d03_Jan_b.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen03puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d03_jan_c_zip_37c281f32ddb_10

d03_Jan_c.zip / d03_Jan_C.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,375

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d03_Jan_c.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d03_Jan_C.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d03_jan_c_zip_37c281f32ddb_4

d03_Jan_c.zip / pen03puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 46

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.52 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Enter feed supkit syr by day |  |
| source_edition | VARCHAR | 0.0% | d03_Jan_c.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen03puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d03_jan_d_zip_a53dd6bafb46_7

d03_Jan_d.zip / pen03puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 46

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.52 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Enter feed supkit syr by day |  |
| source_edition | VARCHAR | 0.0% | d03_Jan_d.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen03puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d03_jan_d_zip_a53dd6bafb46_9

d03_Jan_d.zip / d03_jan_d.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,382

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d03_Jan_d.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d03_jan_d.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d03_jan_r_zip_3faf59093064_4

d03_Jan_r.zip / pen03puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 46

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.52 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Enter feed supkit syr by day |  |
| source_edition | VARCHAR | 0.0% | d03_Jan_r.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen03puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d03_jan_r_zip_3faf59093064_7

d03_Jan_r.zip / D03_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,325

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc cnvx drainabl ost pouch |  |
| source_edition | VARCHAR | 0.0% | d03_Jan_r.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | D03_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d04_jan_zip_988d62b8f873_5

d04_Jan.zip / d04_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,621

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d04_Jan.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d04_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d04_jan_zip_988d62b8f873_6

d04_Jan.zip / pen04puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 46

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.53 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Enter feed supkit syr by day |  |
| source_edition | VARCHAR | 0.0% | d04_Jan.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen04puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d04_janb_zip_60d65617fd82_4

d04_Janb.zip / pen04puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 46

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.53 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Enter feed supkit syr by day |  |
| source_edition | VARCHAR | 0.0% | d04_Janb.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen04puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d04_janb_zip_60d65617fd82_7

d04_Janb.zip / d04_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,629

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d04_Janb.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d04_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d04_janc_zip_2fbd0daada9b_3

d04_Janc.zip / d04_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,640

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d04_Janc.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d04_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d04_janc_zip_2fbd0daada9b_6

d04_Janc.zip / pen04puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 46

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.53 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Enter feed supkit syr by day |  |
| source_edition | VARCHAR | 0.0% | d04_Janc.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen04puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d04_jand_zip_6b2577404d0e_1

d04_Jand.zip / pen04puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 46

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.53 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Enter feed supkit syr by day |  |
| source_edition | VARCHAR | 0.0% | d04_Jand.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen04puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d04_jand_zip_6b2577404d0e_7

d04_Jand.zip / d04_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,582

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d04_Jand.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d04_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jan_b3_zip_1a864c2ca749_2

d05_Jan_b3.zip / d05_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,407

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_b3.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jan_b3_zip_1a864c2ca749_8

d05_Jan_b3.zip / pen05puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 45

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.55 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_b3.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen05puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jan_b_zip_e00246a62997_1

d05_Jan_b.zip / d05_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,403

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_b.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jan_b_zip_e00246a62997_6

d05_Jan_b.zip / pen05puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 45

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.55 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_b.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen05puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jan_c_zip_799c8cd5178c_2

d05_Jan_c.zip / d05_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,464

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_c.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jan_c_zip_799c8cd5178c_8

d05_Jan_c.zip / pen05puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 45

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.55 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_c.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen05puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jan_d_zip_088235f3f468_5

d05_Jan_d.zip / pen05puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 45

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.55 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_d.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen05puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jan_d_zip_088235f3f468_9

d05_Jan_d.zip / d05_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,488

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_d.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jan_r_zip_ad1fcd32c339_2

d05_Jan_r.zip / d05_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,405

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% |  |  |
| AR | VARCHAR | 0.0% |  |  |
| AZ | VARCHAR | 0.0% |  |  |
| CA | VARCHAR | 0.0% |  |  |
| CO | VARCHAR | 0.0% |  |  |
| CT | VARCHAR | 0.0% |  |  |
| DC | VARCHAR | 0.0% |  |  |
| DE | VARCHAR | 0.0% |  |  |
| FL | VARCHAR | 0.0% |  |  |
| GA | VARCHAR | 0.0% |  |  |
| IA | VARCHAR | 0.0% |  |  |
| ID | VARCHAR | 0.0% |  |  |
| IL | VARCHAR | 0.0% |  |  |
| IN | VARCHAR | 0.0% |  |  |
| KS | VARCHAR | 0.0% |  |  |
| KY | VARCHAR | 0.0% |  |  |
| LA | VARCHAR | 0.0% |  |  |
| MA | VARCHAR | 0.0% |  |  |
| MD | VARCHAR | 0.0% |  |  |
| ME | VARCHAR | 0.0% |  |  |
| MI | VARCHAR | 0.0% |  |  |
| MN | VARCHAR | 0.0% |  |  |
| MO | VARCHAR | 0.0% |  |  |
| MS | VARCHAR | 0.0% |  |  |
| MT | VARCHAR | 0.0% |  |  |
| NC | VARCHAR | 0.0% |  |  |
| ND | VARCHAR | 0.0% |  |  |
| NE | VARCHAR | 0.0% |  |  |
| NH | VARCHAR | 0.0% |  |  |
| NJ | VARCHAR | 0.0% |  |  |
| NM | VARCHAR | 0.0% |  |  |
| NV | VARCHAR | 0.0% |  |  |
| NY | VARCHAR | 0.0% |  |  |
| OH | VARCHAR | 0.0% |  |  |
| OK | VARCHAR | 0.0% |  |  |
| OR | VARCHAR | 0.0% |  |  |
| PA | VARCHAR | 0.0% |  |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% |  |  |
| SD | VARCHAR | 0.0% |  |  |
| TN | VARCHAR | 0.0% |  |  |
| TX | VARCHAR | 0.0% |  |  |
| UT | VARCHAR | 0.0% |  |  |
| VA | VARCHAR | 0.0% |  |  |
| VT | VARCHAR | 0.0% |  |  |
| WA | VARCHAR | 0.0% |  |  |
| WI | VARCHAR | 0.0% |  |  |
| WV | VARCHAR | 0.0% |  |  |
| WY | VARCHAR | 0.0% |  |  |
| AK | VARCHAR | 0.0% |  |  |
| HI | VARCHAR | 0.0% |  |  |
| PR | VARCHAR | 0.0% |  |  |
| VI | VARCHAR | 0.0% |  |  |
| Description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_r.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jan_r_zip_ad1fcd32c339_8

d05_Jan_r.zip / pen05puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 45

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.55 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_r.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen05puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jand_zip_b4f545b71935_5

d05_Jand.zip / d05_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,392

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | d05_Jand.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_jand_zip_b4f545b71935_6

d05_Jand.zip / pen05puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 47

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.00 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF adult fluids and electro |  |
| source_edition | VARCHAR | 0.0% | d05_Jand.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen05puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_janr2_zip_80f0dbab2530_4

d05_Janr2.zip / d05_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,404

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | d05_Janr2.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d05_janr2_zip_80f0dbab2530_7

d05_Janr2.zip / pen05puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 45

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.55 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | d05_Janr2.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen05puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_b_zip_5f961197a35a_2

D06_JAN_B.zip / D06_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,571

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00  |  |
| Floor | VARCHAR | 0.0% | $0.00  |  |
| AL | VARCHAR | 0.0% | $0.00  |  |
| AR | VARCHAR | 0.0% | $0.00  |  |
| AZ | VARCHAR | 0.0% | $0.00  |  |
| CA | VARCHAR | 0.0% | $0.00  |  |
| CO | VARCHAR | 0.0% | $0.00  |  |
| CT | VARCHAR | 0.0% | $0.00  |  |
| DC | VARCHAR | 0.0% | $0.00  |  |
| DE | VARCHAR | 0.0% | $0.00  |  |
| FL | VARCHAR | 0.0% | $0.00  |  |
| GA | VARCHAR | 0.0% | $0.00  |  |
| IA | VARCHAR | 0.0% | $0.00  |  |
| ID | VARCHAR | 0.0% | $0.00  |  |
| IL | VARCHAR | 0.0% | $0.00  |  |
| IN | VARCHAR | 0.0% | $0.00  |  |
| KS | VARCHAR | 0.0% | $0.00  |  |
| KY | VARCHAR | 0.0% | $0.00  |  |
| LA | VARCHAR | 0.0% | $0.00  |  |
| MA | VARCHAR | 0.0% | $0.00  |  |
| MD | VARCHAR | 0.0% | $0.00  |  |
| ME | VARCHAR | 0.0% | $0.00  |  |
| MI | VARCHAR | 0.0% | $0.00  |  |
| MN | VARCHAR | 0.0% | $0.00  |  |
| MO | VARCHAR | 0.0% | $0.00  |  |
| MS | VARCHAR | 0.0% | $0.00  |  |
| MT | VARCHAR | 0.0% | $0.00  |  |
| NC | VARCHAR | 0.0% | $0.00  |  |
| ND | VARCHAR | 0.0% | $0.00  |  |
| NE | VARCHAR | 0.0% | $0.00  |  |
| NH | VARCHAR | 0.0% | $0.00  |  |
| NJ | VARCHAR | 0.0% | $0.00  |  |
| NM | VARCHAR | 0.0% | $0.00  |  |
| NV | VARCHAR | 0.0% | $0.00  |  |
| NY | VARCHAR | 0.0% | $0.00  |  |
| OH | VARCHAR | 0.0% | $0.00  |  |
| OK | VARCHAR | 0.0% | $0.00  |  |
| OR | VARCHAR | 0.0% | $0.00  |  |
| PA | VARCHAR | 0.0% | $0.00  |  |
| RI | VARCHAR | 0.0% | $0.00  |  |
| SC | VARCHAR | 0.0% | $0.00  |  |
| SD | VARCHAR | 0.0% | $0.00  |  |
| TN | VARCHAR | 0.0% | $0.00  |  |
| TX | VARCHAR | 0.0% | $0.00  |  |
| UT | VARCHAR | 0.0% | $0.00  |  |
| VA | VARCHAR | 0.0% | $0.00  |  |
| VT | VARCHAR | 0.0% | $0.00  |  |
| WA | VARCHAR | 0.0% | $0.00  |  |
| WI | VARCHAR | 0.0% | $0.00  |  |
| WV | VARCHAR | 0.0% | $0.00  |  |
| WY | VARCHAR | 0.0% | $0.00  |  |
| AK | VARCHAR | 0.0% | $0.00  |  |
| HI | VARCHAR | 0.0% | $0.00  |  |
| PR | VARCHAR | 0.0% | $0.00  |  |
| VI | VARCHAR | 0.0% | $0.00  |  |
| Description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_B.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | D06_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_b_zip_5f961197a35a_5

D06_JAN_B.zip / pen06puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 44

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.56  |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_B.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen06puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_c2_zip_1bd840662d9b_2

D06_JAN_C2.zip / DME_jan2.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00  |  |
| Floor | VARCHAR | 0.0% | $0.00  |  |
| AL | VARCHAR | 0.0% | $0.00  |  |
| AR | VARCHAR | 0.0% | $0.00  |  |
| AZ | VARCHAR | 0.0% | $0.00  |  |
| CA | VARCHAR | 0.0% | $0.00  |  |
| CO | VARCHAR | 0.0% | $0.00  |  |
| CT | VARCHAR | 0.0% | $0.00  |  |
| DC | VARCHAR | 0.0% | $0.00  |  |
| DE | VARCHAR | 0.0% | $0.00  |  |
| FL | VARCHAR | 0.0% | $0.00  |  |
| GA | VARCHAR | 0.0% | $0.00  |  |
| IA | VARCHAR | 0.0% | $0.00  |  |
| ID | VARCHAR | 0.0% | $0.00  |  |
| IL | VARCHAR | 0.0% | $0.00  |  |
| IN | VARCHAR | 0.0% | $0.00  |  |
| KS | VARCHAR | 0.0% | $0.00  |  |
| KY | VARCHAR | 0.0% | $0.00  |  |
| LA | VARCHAR | 0.0% | $0.00  |  |
| MA | VARCHAR | 0.0% | $0.00  |  |
| MD | VARCHAR | 0.0% | $0.00  |  |
| ME | VARCHAR | 0.0% | $0.00  |  |
| MI | VARCHAR | 0.0% | $0.00  |  |
| MN | VARCHAR | 0.0% | $0.00  |  |
| MO | VARCHAR | 0.0% | $0.00  |  |
| MS | VARCHAR | 0.0% | $0.00  |  |
| MT | VARCHAR | 0.0% | $0.00  |  |
| NC | VARCHAR | 0.0% | $0.00  |  |
| ND | VARCHAR | 0.0% | $0.00  |  |
| NE | VARCHAR | 0.0% | $0.00  |  |
| NH | VARCHAR | 0.0% | $0.00  |  |
| NJ | VARCHAR | 0.0% | $0.00  |  |
| NM | VARCHAR | 0.0% | $0.00  |  |
| NV | VARCHAR | 0.0% | $0.00  |  |
| NY | VARCHAR | 0.0% | $0.00  |  |
| OH | VARCHAR | 0.0% | $0.00  |  |
| OK | VARCHAR | 0.0% | $0.00  |  |
| OR | VARCHAR | 0.0% | $0.00  |  |
| PA | VARCHAR | 0.0% | $0.00  |  |
| RI | VARCHAR | 0.0% | $0.00  |  |
| SC | VARCHAR | 0.0% | $0.00  |  |
| SD | VARCHAR | 0.0% | $0.00  |  |
| TN | VARCHAR | 0.0% | $0.00  |  |
| TX | VARCHAR | 0.0% | $0.00  |  |
| UT | VARCHAR | 0.0% | $0.00  |  |
| VA | VARCHAR | 0.0% | $0.00  |  |
| VT | VARCHAR | 0.0% | $0.00  |  |
| WA | VARCHAR | 0.0% | $0.00  |  |
| WI | VARCHAR | 0.0% | $0.00  |  |
| WV | VARCHAR | 0.0% | $0.00  |  |
| WY | VARCHAR | 0.0% | $0.00  |  |
| AK | VARCHAR | 0.0% | $0.00  |  |
| HI | VARCHAR | 0.0% | $0.00  |  |
| PR | VARCHAR | 0.0% | $0.00  |  |
| VI | VARCHAR | 0.0% | $0.00  |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_C2.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME_jan2.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_c2_zip_1bd840662d9b_8

D06_JAN_C2.zip / pen06puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 44

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.00 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_C2.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen06puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_d_zip_08d40db6cb52_2

D06_JAN_D.zip / pen06puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 44

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.56  |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_D.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen06puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_d_zip_08d40db6cb52_8

D06_JAN_D.zip / d06_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,595

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_D.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_f_zip_56cef7d76ce6_2

D06_JAN_F.zip / d06_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,656

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00  |  |
| Floor | VARCHAR | 0.0% | $0.00  |  |
| AL | VARCHAR | 0.0% | $0.00  |  |
| AR | VARCHAR | 0.0% | $0.00  |  |
| AZ | VARCHAR | 0.0% | $0.00  |  |
| CA | VARCHAR | 0.0% | $0.00  |  |
| CO | VARCHAR | 0.0% | $0.00  |  |
| CT | VARCHAR | 0.0% | $0.00  |  |
| DC | VARCHAR | 0.0% | $0.00  |  |
| DE | VARCHAR | 0.0% | $0.00  |  |
| FL | VARCHAR | 0.0% | $0.00  |  |
| GA | VARCHAR | 0.0% | $0.00  |  |
| IA | VARCHAR | 0.0% | $0.00  |  |
| ID | VARCHAR | 0.0% | $0.00  |  |
| IL | VARCHAR | 0.0% | $0.00  |  |
| IN | VARCHAR | 0.0% | $0.00  |  |
| KS | VARCHAR | 0.0% | $0.00  |  |
| KY | VARCHAR | 0.0% | $0.00  |  |
| LA | VARCHAR | 0.0% | $0.00  |  |
| MA | VARCHAR | 0.0% | $0.00  |  |
| MD | VARCHAR | 0.0% | $0.00  |  |
| ME | VARCHAR | 0.0% | $0.00  |  |
| MI | VARCHAR | 0.0% | $0.00  |  |
| MN | VARCHAR | 0.0% | $0.00  |  |
| MO | VARCHAR | 0.0% | $0.00  |  |
| MS | VARCHAR | 0.0% | $0.00  |  |
| MT | VARCHAR | 0.0% | $0.00  |  |
| NC | VARCHAR | 0.0% | $0.00  |  |
| ND | VARCHAR | 0.0% | $0.00  |  |
| NE | VARCHAR | 0.0% | $0.00  |  |
| NH | VARCHAR | 0.0% | $0.00  |  |
| NJ | VARCHAR | 0.0% | $0.00  |  |
| NM | VARCHAR | 0.0% | $0.00  |  |
| NV | VARCHAR | 0.0% | $0.00  |  |
| NY | VARCHAR | 0.0% | $0.00  |  |
| OH | VARCHAR | 0.0% | $0.00  |  |
| OK | VARCHAR | 0.0% | $0.00  |  |
| OR | VARCHAR | 0.0% | $0.00  |  |
| PA | VARCHAR | 0.0% | $0.00  |  |
| RI | VARCHAR | 0.0% | $0.00  |  |
| SC | VARCHAR | 0.0% | $0.00  |  |
| SD | VARCHAR | 0.0% | $0.00  |  |
| TN | VARCHAR | 0.0% | $0.00  |  |
| TX | VARCHAR | 0.0% | $0.00  |  |
| UT | VARCHAR | 0.0% | $0.00  |  |
| VA | VARCHAR | 0.0% | $0.00  |  |
| VT | VARCHAR | 0.0% | $0.00  |  |
| WA | VARCHAR | 0.0% | $0.00  |  |
| WI | VARCHAR | 0.0% | $0.00  |  |
| WV | VARCHAR | 0.0% | $0.00  |  |
| WY | VARCHAR | 0.0% | $0.00  |  |
| AK | VARCHAR | 0.0% | $0.00  |  |
| HI | VARCHAR | 0.0% | $0.00  |  |
| PR | VARCHAR | 0.0% | $0.00  |  |
| VI | VARCHAR | 0.0% | $0.00  |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_F.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_f_zip_56cef7d76ce6_6

D06_JAN_F.zip / pen06puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 44

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.56  |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_F.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen06puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_h_zip_8c03fb1d5113_4

D06_JAN_H.zip / pen06puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 44

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.56  |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_H.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen06puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_h_zip_8c03fb1d5113_8

D06_JAN_H.zip / d06_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,656

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_H.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_i_zip_b35c4548fa31_3

D06_JAN_I.zip / pen06puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 44

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.56  |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_I.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen06puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_i_zip_b35c4548fa31_6

D06_JAN_I.zip / d06_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,656

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% |  |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_I.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_r_zip_19dd94001e3f_4

d06_jan_r.zip / pen06puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 44

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.56  |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | d06_jan_r.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen06puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_r_zip_19dd94001e3f_9

d06_jan_r.zip / D06_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,567

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | d06_jan_r.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | D06_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_zip_94d4aae4d8d8_3

d06_jan.zip / d06_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,568

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | d06_jan.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d06_jan_zip_94d4aae4d8d8_8

d06_jan.zip / pen06puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 44

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | $0.00 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | d06_jan.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen06puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d07_jan_c_b7c8c3ee8ed7_4

D07_Jan_C / pen07puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 44

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.58 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D07_Jan_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen07puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d07_jan_c_b7c8c3ee8ed7_7

D07_Jan_C / d07_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,642

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00  |  |
| Floor | VARCHAR | 0.0% | $0.00  |  |
| AL | VARCHAR | 0.0% | $0.00  |  |
| AR | VARCHAR | 0.0% | $0.00  |  |
| AZ | VARCHAR | 0.0% | $0.00  |  |
| CA | VARCHAR | 0.0% | $0.00  |  |
| CO | VARCHAR | 0.0% | $0.00  |  |
| CT | VARCHAR | 0.0% | $0.00  |  |
| DC | VARCHAR | 0.0% | $0.00  |  |
| DE | VARCHAR | 0.0% | $0.00  |  |
| FL | VARCHAR | 0.0% | $0.00  |  |
| GA | VARCHAR | 0.0% | $0.00  |  |
| IA | VARCHAR | 0.0% | $0.00  |  |
| ID | VARCHAR | 0.0% | $0.00  |  |
| IL | VARCHAR | 0.0% | $0.00  |  |
| IN | VARCHAR | 0.0% | $0.00  |  |
| KS | VARCHAR | 0.0% | $0.00  |  |
| KY | VARCHAR | 0.0% | $0.00  |  |
| LA | VARCHAR | 0.0% | $0.00  |  |
| MA | VARCHAR | 0.0% | $0.00  |  |
| MD | VARCHAR | 0.0% | $0.00  |  |
| ME | VARCHAR | 0.0% | $0.00  |  |
| MI | VARCHAR | 0.0% | $0.00  |  |
| MN | VARCHAR | 0.0% | $0.00  |  |
| MO | VARCHAR | 0.0% | $0.00  |  |
| MS | VARCHAR | 0.0% | $0.00  |  |
| MT | VARCHAR | 0.0% | $0.00  |  |
| NC | VARCHAR | 0.0% | $0.00  |  |
| ND | VARCHAR | 0.0% | $0.00  |  |
| NE | VARCHAR | 0.0% | $0.00  |  |
| NH | VARCHAR | 0.0% | $0.00  |  |
| NJ | VARCHAR | 0.0% | $0.00  |  |
| NM | VARCHAR | 0.0% | $0.00  |  |
| NV | VARCHAR | 0.0% | $0.00  |  |
| NY | VARCHAR | 0.0% | $0.00  |  |
| OH | VARCHAR | 0.0% | $0.00  |  |
| OK | VARCHAR | 0.0% | $0.00  |  |
| OR | VARCHAR | 0.0% | $0.00  |  |
| PA | VARCHAR | 0.0% | $0.00  |  |
| RI | VARCHAR | 0.0% | $0.00  |  |
| SC | VARCHAR | 0.0% | $0.00  |  |
| SD | VARCHAR | 0.0% | $0.00  |  |
| TN | VARCHAR | 0.0% | $0.00  |  |
| TX | VARCHAR | 0.0% | $0.00  |  |
| UT | VARCHAR | 0.0% | $0.00  |  |
| VA | VARCHAR | 0.0% | $0.00  |  |
| VT | VARCHAR | 0.0% | $0.00  |  |
| WA | VARCHAR | 0.0% | $0.00  |  |
| WI | VARCHAR | 0.0% | $0.00  |  |
| WV | VARCHAR | 0.0% | $0.00  |  |
| WY | VARCHAR | 0.0% | $0.00  |  |
| AK | VARCHAR | 0.0% | $0.00  |  |
| HI | VARCHAR | 0.0% | $0.00  |  |
| PR | VARCHAR | 0.0% | $0.00  |  |
| VI | VARCHAR | 0.0% | $0.00  |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D07_Jan_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d07_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d07_jan_r_zip_3d1319ba892f_3

D07_JAN_R.zip / pen07puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 44

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.58 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D07_JAN_R.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen07puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d07_jan_r_zip_3d1319ba892f_7

D07_JAN_R.zip / d07_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,644

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% |  |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | D07_JAN_R.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d07_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d07_jan_zip_fed89903f9a7_3

D07_JAN.zip / d07_jan.xls - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,644

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | D07_JAN.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d07_jan.xls |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d07_jan_zip_fed89903f9a7_6

D07_JAN.zip / pen07puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 44

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.58 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D07_JAN.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen07puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d08_jan_c_zip_48d9338b9d30_2

D08_Jan_C.zip / pen08puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 45

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.6 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D08_Jan_C.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen08puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d08_jan_c_zip_48d9338b9d30_6

D08_Jan_C.zip / d08_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,631

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | D08_Jan_C.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d08_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d08_janr2_zip_9b8dc1a8691a_1

D08_JANR2.zip / pen08puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 45

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.6 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D08_JANR2.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen08puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d08_janr2_zip_9b8dc1a8691a_6

D08_JANR2.zip / d08_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,631

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | D08_JANR2.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d08_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d09_jan_c_9b49d80dc39c_2

D09_Jan_C / d09_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,998

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | D09_Jan_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d09_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d09_jan_c_9b49d80dc39c_8

D09_Jan_C / pen09puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.54 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D09_Jan_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen09puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d09_janr_zip_160b932d44e4_5

D09_JanR.zip / pen09puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.54 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | D09_JanR.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen09puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d09_janr_zip_160b932d44e4_7

D09_JanR.zip / d09_jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,998

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | D09_JanR.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d09_jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d10_janr_90e7e141eda2_2

d10_janR / d10_janR.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (cp1252).

Rows: 2,990

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | d10_janR | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d10_janR.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_d10_janr_90e7e141eda2_7

d10_janR / pen10puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.54 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | d10_janR | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen10puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme00_b_zip_374e0ad98954_6

DME00_B.zip / dmeq2chg.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 134

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4232 |  |
| MOD | VARCHAR | 0.0% |  |  |
| CARR | VARCHAR | 0.0% | AK |  |
| CEILING | VARCHAR | 0.0% | 0 |  |
| CEILING__5 | VARCHAR | 0.0% |  |  |
| FLOOR | VARCHAR | 0.0% | 0 |  |
| FLOOR__7 | VARCHAR | 0.0% |  |  |
| PRICECY | VARCHAR | 0.0% | 1186.79 |  |
| PRICE | VARCHAR | 0.0% |  |  |
| DIFFERENCE | VARCHAR | 0.0% | -1031.48 |  |
| source_edition | VARCHAR | 0.0% | DME00_B.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | dmeq2chg.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme00_b_zip_374e0ad98954_9

DME00_B.zip / dme00st.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,068

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 22 nf deep cycl acid battery |  |
| source_edition | VARCHAR | 0.0% | DME00_B.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | dme00st.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme00_c_zip_e28f97344914_3

DME00_C.zip / dme00st.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,096

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME00_C.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | dme00st.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme00_c_zip_e28f97344914_5

DME00_C.zip / dmeq3chg.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 1,697

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | K0440 |  |
| MOD | VARCHAR | 0.0% |  |  |
| CARR | VARCHAR | 0.0% | AK |  |
| CEILING | VARCHAR | 0.0% | $1,074.55 |  |
| CEILING__5 | VARCHAR | 0.0% |  |  |
| FLOOR | VARCHAR | 0.0% | $1,261.88 |  |
| FLOOR__7 | VARCHAR | 0.0% |  |  |
| PRICECY | VARCHAR | 0.0% | $1,008.52 |  |
| PRICE | VARCHAR | 0.0% |  |  |
| DIFFERENCE | VARCHAR | 0.0% | $0.00 |  |
| source_edition | VARCHAR | 0.0% | DME00_C.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | dmeq3chg.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme01_a_zip_95fa3fa1f995_7

DME01_A.zip / DME01ST.CSV - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,193

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 22 nf deep cycl acid battery |  |
| source_edition | VARCHAR | 0.0% | DME01_A.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME01ST.CSV |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme10_c_dbce01b2ed30_2

DME10_C / July 2010 DMEPUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,990

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME10_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | July 2010 DMEPUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme10_c_dbce01b2ed30_6

DME10_C / pen10puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.54 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME10_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen10puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme10_oct_39e01a877a05_1

DME10_OCT / pen10puf.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.54 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME10_OCT | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | pen10puf.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme10_oct_39e01a877a05_7

DME10_OCT / DMEPOS Oct 2010 Release.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,990

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00  |  |
| Floor | VARCHAR | 0.0% | $0.00  |  |
| AL | VARCHAR | 0.0% | $0.00  |  |
| AR | VARCHAR | 0.0% | $0.00  |  |
| AZ | VARCHAR | 0.0% | $0.00  |  |
| CA | VARCHAR | 0.0% | $0.00  |  |
| CO | VARCHAR | 0.0% | $0.00  |  |
| CT | VARCHAR | 0.0% | $0.00  |  |
| DC | VARCHAR | 0.0% | $0.00  |  |
| DE | VARCHAR | 0.0% | $0.00  |  |
| FL | VARCHAR | 0.0% | $0.00  |  |
| GA | VARCHAR | 0.0% | $0.00  |  |
| IA | VARCHAR | 0.0% | $0.00  |  |
| ID | VARCHAR | 0.0% | $0.00  |  |
| IL | VARCHAR | 0.0% | $0.00  |  |
| IN | VARCHAR | 0.0% | $0.00  |  |
| KS | VARCHAR | 0.0% | $0.00  |  |
| KY | VARCHAR | 0.0% | $0.00  |  |
| LA | VARCHAR | 0.0% | $0.00  |  |
| MA | VARCHAR | 0.0% | $0.00  |  |
| MD | VARCHAR | 0.0% | $0.00  |  |
| ME | VARCHAR | 0.0% | $0.00  |  |
| MI | VARCHAR | 0.0% | $0.00  |  |
| MN | VARCHAR | 0.0% | $0.00  |  |
| MO | VARCHAR | 0.0% | $0.00  |  |
| MS | VARCHAR | 0.0% | $0.00  |  |
| MT | VARCHAR | 0.0% | $0.00  |  |
| NC | VARCHAR | 0.0% | $0.00  |  |
| ND | VARCHAR | 0.0% | $0.00  |  |
| NE | VARCHAR | 0.0% | $0.00  |  |
| NH | VARCHAR | 0.0% | $0.00  |  |
| NJ | VARCHAR | 0.0% | $0.00  |  |
| NM | VARCHAR | 0.0% | $0.00  |  |
| NV | VARCHAR | 0.0% | $0.00  |  |
| NY | VARCHAR | 0.0% | $0.00  |  |
| OH | VARCHAR | 0.0% | $0.00  |  |
| OK | VARCHAR | 0.0% | $0.00  |  |
| OR | VARCHAR | 0.0% | $0.00  |  |
| PA | VARCHAR | 0.0% | $0.00  |  |
| RI | VARCHAR | 0.0% | $0.00  |  |
| SC | VARCHAR | 0.0% | $0.00  |  |
| SD | VARCHAR | 0.0% | $0.00  |  |
| TN | VARCHAR | 0.0% | $0.00  |  |
| TX | VARCHAR | 0.0% | $0.00  |  |
| UT | VARCHAR | 0.0% | $0.00  |  |
| VA | VARCHAR | 0.0% | $0.00  |  |
| VT | VARCHAR | 0.0% | $0.00  |  |
| WA | VARCHAR | 0.0% | $0.00  |  |
| WI | VARCHAR | 0.0% | $0.00  |  |
| WV | VARCHAR | 0.0% | $0.00  |  |
| WY | VARCHAR | 0.0% | $0.00  |  |
| AK | VARCHAR | 0.0% | $0.00  |  |
| HI | VARCHAR | 0.0% | $0.00  |  |
| PR | VARCHAR | 0.0% | $0.00  |  |
| VI | VARCHAR | 0.0% | $0.00  |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME10_OCT | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS Oct 2010 Release.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme11_a_15d874fd6d60_3

DME11_A / DME2011 PENPUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.54 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME11_A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2011 PENPUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme11_a_15d874fd6d60_6

DME11_A / DME2011JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,986

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME11_A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2011JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme11_c_ce0b1aa9c713_1

DME11_C / DME2011 PENPUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.54 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME11_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2011 PENPUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme11_c_ce0b1aa9c713_7

DME11_C / DME11_JULY.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,984

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME11_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME11_JULY.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme12_a_cba11b35dcd0_1

DME12_A / DME2012 JAN PEN PUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.55 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME12_A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2012 JAN PEN PUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme12_a_cba11b35dcd0_4

DME12_A / DME2012 JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,987

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME12_A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2012 JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme12_c_dc50fc31a74a_2

DME12_C / DME2012 PEN PUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.55 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME12_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2012 PEN PUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme12_c_dc50fc31a74a_5

DME12_C / DME2012 JUL.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,987

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00  |  |
| Floor | VARCHAR | 0.0% | $0.00  |  |
| AL | VARCHAR | 0.0% | $0.00  |  |
| AR | VARCHAR | 0.0% | $0.00  |  |
| AZ | VARCHAR | 0.0% | $0.00  |  |
| CA | VARCHAR | 0.0% | $0.00  |  |
| CO | VARCHAR | 0.0% | $0.00  |  |
| CT | VARCHAR | 0.0% | $0.00  |  |
| DC | VARCHAR | 0.0% | $0.00  |  |
| DE | VARCHAR | 0.0% | $0.00  |  |
| FL | VARCHAR | 0.0% | $0.00  |  |
| GA | VARCHAR | 0.0% | $0.00  |  |
| IA | VARCHAR | 0.0% | $0.00  |  |
| ID | VARCHAR | 0.0% | $0.00  |  |
| IL | VARCHAR | 0.0% | $0.00  |  |
| IN | VARCHAR | 0.0% | $0.00  |  |
| KS | VARCHAR | 0.0% | $0.00  |  |
| KY | VARCHAR | 0.0% | $0.00  |  |
| LA | VARCHAR | 0.0% | $0.00  |  |
| MA | VARCHAR | 0.0% | $0.00  |  |
| MD | VARCHAR | 0.0% | $0.00  |  |
| ME | VARCHAR | 0.0% | $0.00  |  |
| MI | VARCHAR | 0.0% | $0.00  |  |
| MN | VARCHAR | 0.0% | $0.00  |  |
| MO | VARCHAR | 0.0% | $0.00  |  |
| MS | VARCHAR | 0.0% | $0.00  |  |
| MT | VARCHAR | 0.0% | $0.00  |  |
| NC | VARCHAR | 0.0% | $0.00  |  |
| ND | VARCHAR | 0.0% | $0.00  |  |
| NE | VARCHAR | 0.0% | $0.00  |  |
| NH | VARCHAR | 0.0% | $0.00  |  |
| NJ | VARCHAR | 0.0% | $0.00  |  |
| NM | VARCHAR | 0.0% | $0.00  |  |
| NV | VARCHAR | 0.0% | $0.00  |  |
| NY | VARCHAR | 0.0% | $0.00  |  |
| OH | VARCHAR | 0.0% | $0.00  |  |
| OK | VARCHAR | 0.0% | $0.00  |  |
| OR | VARCHAR | 0.0% | $0.00  |  |
| PA | VARCHAR | 0.0% | $0.00  |  |
| RI | VARCHAR | 0.0% | $0.00  |  |
| SC | VARCHAR | 0.0% | $0.00  |  |
| SD | VARCHAR | 0.0% | $0.00  |  |
| TN | VARCHAR | 0.0% | $0.00  |  |
| TX | VARCHAR | 0.0% | $0.00  |  |
| UT | VARCHAR | 0.0% | $0.00  |  |
| VA | VARCHAR | 0.0% | $0.00  |  |
| VT | VARCHAR | 0.0% | $0.00  |  |
| WA | VARCHAR | 0.0% | $0.00  |  |
| WI | VARCHAR | 0.0% | $0.00  |  |
| WV | VARCHAR | 0.0% | $0.00  |  |
| WY | VARCHAR | 0.0% | $0.00  |  |
| AK | VARCHAR | 0.0% | $0.00  |  |
| HI | VARCHAR | 0.0% | $0.00  |  |
| PR | VARCHAR | 0.0% | $0.00  |  |
| VI | VARCHAR | 0.0% | $0.00  |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME12_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2012 JUL.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme13_a_zip_2b2583d6e336_1

DME13_A.zip / DME2013 JAN PEN PUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.55 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME13_A.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2013 JAN PEN PUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme13_a_zip_2b2583d6e336_4

DME13_A.zip / DME2013 JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,989

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME13_A.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2013 JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme13_b_zip_007c3f301d73_1

DME13_B.zip / DME2013 APR.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,989

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME13_B.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2013 APR.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme13_b_zip_007c3f301d73_4

DME13_B.zip / DME2013 JAN PEN PUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.55 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME13_B.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2013 JAN PEN PUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme13_c_83226d3baeb1_1

DME13-C / DME2013 JAN PEN PUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.55 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | EF blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME13-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2013 JAN PEN PUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme13_c_83226d3baeb1_4

DME13-C / DME2013 JUL.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,990

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME13-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2013 JUL.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme14_a_1076976ba37a_1

DME14_A / DME2014 JAN PEN PUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.56 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME14_A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2014 JAN PEN PUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme14_a_1076976ba37a_4

DME14_A / DME2014 Jan_V3.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,004

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00  |  |
| Floor | VARCHAR | 0.0% | $0.00  |  |
| AL | VARCHAR | 0.0% | $0.00  |  |
| AR | VARCHAR | 0.0% | $0.00  |  |
| AZ | VARCHAR | 0.0% | $0.00  |  |
| CA | VARCHAR | 0.0% | $0.00  |  |
| CO | VARCHAR | 0.0% | $0.00  |  |
| CT | VARCHAR | 0.0% | $0.00  |  |
| DC | VARCHAR | 0.0% | $0.00  |  |
| DE | VARCHAR | 0.0% | $0.00  |  |
| FL | VARCHAR | 0.0% | $0.00  |  |
| GA | VARCHAR | 0.0% | $0.00  |  |
| IA | VARCHAR | 0.0% | $0.00  |  |
| ID | VARCHAR | 0.0% | $0.00  |  |
| IL | VARCHAR | 0.0% | $0.00  |  |
| IN | VARCHAR | 0.0% | $0.00  |  |
| KS | VARCHAR | 0.0% | $0.00  |  |
| KY | VARCHAR | 0.0% | $0.00  |  |
| LA | VARCHAR | 0.0% | $0.00  |  |
| MA | VARCHAR | 0.0% | $0.00  |  |
| MD | VARCHAR | 0.0% | $0.00  |  |
| ME | VARCHAR | 0.0% | $0.00  |  |
| MI | VARCHAR | 0.0% | $0.00  |  |
| MN | VARCHAR | 0.0% | $0.00  |  |
| MO | VARCHAR | 0.0% | $0.00  |  |
| MS | VARCHAR | 0.0% | $0.00  |  |
| MT | VARCHAR | 0.0% | $0.00  |  |
| NC | VARCHAR | 0.0% | $0.00  |  |
| ND | VARCHAR | 0.0% | $0.00  |  |
| NE | VARCHAR | 0.0% | $0.00  |  |
| NH | VARCHAR | 0.0% | $0.00  |  |
| NJ | VARCHAR | 0.0% | $0.00  |  |
| NM | VARCHAR | 0.0% | $0.00  |  |
| NV | VARCHAR | 0.0% | $0.00  |  |
| NY | VARCHAR | 0.0% | $0.00  |  |
| OH | VARCHAR | 0.0% | $0.00  |  |
| OK | VARCHAR | 0.0% | $0.00  |  |
| OR | VARCHAR | 0.0% | $0.00  |  |
| PA | VARCHAR | 0.0% | $0.00  |  |
| RI | VARCHAR | 0.0% | $0.00  |  |
| SC | VARCHAR | 0.0% | $0.00  |  |
| SD | VARCHAR | 0.0% | $0.00  |  |
| TN | VARCHAR | 0.0% | $0.00  |  |
| TX | VARCHAR | 0.0% | $0.00  |  |
| UT | VARCHAR | 0.0% | $0.00  |  |
| VA | VARCHAR | 0.0% | $0.00  |  |
| VT | VARCHAR | 0.0% | $0.00  |  |
| WA | VARCHAR | 0.0% | $0.00  |  |
| WI | VARCHAR | 0.0% | $0.00  |  |
| WV | VARCHAR | 0.0% | $0.00  |  |
| WY | VARCHAR | 0.0% | $0.00  |  |
| AK | VARCHAR | 0.0% | $0.00  |  |
| HI | VARCHAR | 0.0% | $0.00  |  |
| PR | VARCHAR | 0.0% | $0.00  |  |
| VI | VARCHAR | 0.0% | $0.00  |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME14_A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2014 Jan_V3.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme14_b_2ff89caac3c0_1

DME14_B / DME2014 APR_v4.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,870

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% |  |  |
| Ceiling | VARCHAR | 0.0% | $0.00  |  |
| Floor | VARCHAR | 0.0% | $0.00  |  |
| AL | VARCHAR | 0.0% | $0.00  |  |
| AR | VARCHAR | 0.0% | $0.00  |  |
| AZ | VARCHAR | 0.0% | $0.00  |  |
| CA | VARCHAR | 0.0% | $0.00  |  |
| CO | VARCHAR | 0.0% | $0.00  |  |
| CT | VARCHAR | 0.0% | $0.00  |  |
| DC | VARCHAR | 0.0% | $0.00  |  |
| DE | VARCHAR | 0.0% | $0.00  |  |
| FL | VARCHAR | 0.0% | $0.00  |  |
| GA | VARCHAR | 0.0% | $0.00  |  |
| IA | VARCHAR | 0.0% | $0.00  |  |
| ID | VARCHAR | 0.0% | $0.00  |  |
| IL | VARCHAR | 0.0% | $0.00  |  |
| IN | VARCHAR | 0.0% | $0.00  |  |
| KS | VARCHAR | 0.0% | $0.00  |  |
| KY | VARCHAR | 0.0% | $0.00  |  |
| LA | VARCHAR | 0.0% | $0.00  |  |
| MA | VARCHAR | 0.0% | $0.00  |  |
| MD | VARCHAR | 0.0% | $0.00  |  |
| ME | VARCHAR | 0.0% | $0.00  |  |
| MI | VARCHAR | 0.0% | $0.00  |  |
| MN | VARCHAR | 0.0% | $0.00  |  |
| MO | VARCHAR | 0.0% | $0.00  |  |
| MS | VARCHAR | 0.0% | $0.00  |  |
| MT | VARCHAR | 0.0% | $0.00  |  |
| NC | VARCHAR | 0.0% | $0.00  |  |
| ND | VARCHAR | 0.0% | $0.00  |  |
| NE | VARCHAR | 0.0% | $0.00  |  |
| NH | VARCHAR | 0.0% | $0.00  |  |
| NJ | VARCHAR | 0.0% | $0.00  |  |
| NM | VARCHAR | 0.0% | $0.00  |  |
| NV | VARCHAR | 0.0% | $0.00  |  |
| NY | VARCHAR | 0.0% | $0.00  |  |
| OH | VARCHAR | 0.0% | $0.00  |  |
| OK | VARCHAR | 0.0% | $0.00  |  |
| OR | VARCHAR | 0.0% | $0.00  |  |
| PA | VARCHAR | 0.0% | $0.00  |  |
| RI | VARCHAR | 0.0% | $0.00  |  |
| SC | VARCHAR | 0.0% | $0.00  |  |
| SD | VARCHAR | 0.0% | $0.00  |  |
| TN | VARCHAR | 0.0% | $0.00  |  |
| TX | VARCHAR | 0.0% | $0.00  |  |
| UT | VARCHAR | 0.0% | $0.00  |  |
| VA | VARCHAR | 0.0% | $0.00  |  |
| VT | VARCHAR | 0.0% | $0.00  |  |
| WA | VARCHAR | 0.0% | $0.00  |  |
| WI | VARCHAR | 0.0% | $0.00  |  |
| WV | VARCHAR | 0.0% | $0.00  |  |
| WY | VARCHAR | 0.0% | $0.00  |  |
| AK | VARCHAR | 0.0% | $0.00  |  |
| HI | VARCHAR | 0.0% | $0.00  |  |
| PR | VARCHAR | 0.0% | $0.00  |  |
| VI | VARCHAR | 0.0% | $0.00  |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME14_B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2014 APR_v4.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme14_b_2ff89caac3c0_4

DME14_B / DME2014 JAN PEN PUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.56 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME14_B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2014 JAN PEN PUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme14_c_f8a7281cd5b1_1

DME14_C / DME2014 JAN PEN PUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MODIFIER 1 | VARCHAR | 0.0% |  |  |
| MODIFIER 2 | VARCHAR | 0.0% |  |  |
| FEE SCHEDULE | VARCHAR | 0.0% | 0.56 |  |
| SHORT DESCRIPTION | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME14_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2014 JAN PEN PUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme14_c_f8a7281cd5b1_4

DME14_C / DME2014 OCT.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,872

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0 |  |
| Floor | VARCHAR | 0.0% | 0 |  |
| AL | VARCHAR | 0.0% | 0 |  |
| AR | VARCHAR | 0.0% | 0 |  |
| AZ | VARCHAR | 0.0% | 0 |  |
| CA | VARCHAR | 0.0% | 0 |  |
| CO | VARCHAR | 0.0% | 0 |  |
| CT | VARCHAR | 0.0% | 0 |  |
| DC | VARCHAR | 0.0% | 0 |  |
| DE | VARCHAR | 0.0% | 0 |  |
| FL | VARCHAR | 0.0% | 0 |  |
| GA | VARCHAR | 0.0% | 0 |  |
| IA | VARCHAR | 0.0% | 0 |  |
| ID | VARCHAR | 0.0% | 0 |  |
| IL | VARCHAR | 0.0% | 0 |  |
| IN | VARCHAR | 0.0% | 0 |  |
| KS | VARCHAR | 0.0% | 0 |  |
| KY | VARCHAR | 0.0% | 0 |  |
| LA | VARCHAR | 0.0% | 0 |  |
| MA | VARCHAR | 0.0% | 0 |  |
| MD | VARCHAR | 0.0% | 0 |  |
| ME | VARCHAR | 0.0% | 0 |  |
| MI | VARCHAR | 0.0% | 0 |  |
| MN | VARCHAR | 0.0% | 0 |  |
| MO | VARCHAR | 0.0% | 0 |  |
| MS | VARCHAR | 0.0% | 0 |  |
| MT | VARCHAR | 0.0% | 0 |  |
| NC | VARCHAR | 0.0% | 0 |  |
| ND | VARCHAR | 0.0% | 0 |  |
| NE | VARCHAR | 0.0% | 0 |  |
| NH | VARCHAR | 0.0% | 0 |  |
| NJ | VARCHAR | 0.0% | 0 |  |
| NM | VARCHAR | 0.0% | 0 |  |
| NV | VARCHAR | 0.0% | 0 |  |
| NY | VARCHAR | 0.0% | 0 |  |
| OH | VARCHAR | 0.0% | 0 |  |
| OK | VARCHAR | 0.0% | 0 |  |
| OR | VARCHAR | 0.0% | 0 |  |
| PA | VARCHAR | 0.0% | 0 |  |
| RI | VARCHAR | 0.0% | 0 |  |
| SC | VARCHAR | 0.0% | 0 |  |
| SD | VARCHAR | 0.0% | 0 |  |
| TN | VARCHAR | 0.0% | 0 |  |
| TX | VARCHAR | 0.0% | 0 |  |
| UT | VARCHAR | 0.0% | 0 |  |
| VA | VARCHAR | 0.0% | 0 |  |
| VT | VARCHAR | 0.0% | 0 |  |
| WA | VARCHAR | 0.0% | 0 |  |
| WI | VARCHAR | 0.0% | 0 |  |
| WV | VARCHAR | 0.0% | 0 |  |
| WY | VARCHAR | 0.0% | 0 |  |
| AK | VARCHAR | 0.0% | 0 |  |
| HI | VARCHAR | 0.0% | 0 |  |
| PR | VARCHAR | 0.0% | 0 |  |
| VI | VARCHAR | 0.0% | 0 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME14_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2014 OCT.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme15_a_7f653eb16127_1

DME15-A / DME2015_JAN_V1125.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,873

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME15-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2015_JAN_V1125.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme15_a_7f653eb16127_5

DME15-A / DMEPEN_JAN_V1110.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| YEAR | VARCHAR | 0.0% | 2015 |  |
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Modifier 1 | VARCHAR | 0.0% |  |  |
| Modifier 2 | VARCHAR | 0.0% |  |  |
| National Fee Schedule | VARCHAR | 0.0% | $0.57 |  |
| Short Descriptor | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME15-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN_V1110.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme15_c_2859f2212b83_1

DME15-C / DME2015_July.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,871

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | $0.00 |  |
| Floor | VARCHAR | 0.0% | $0.00 |  |
| AL | VARCHAR | 0.0% | $0.00 |  |
| AR | VARCHAR | 0.0% | $0.00 |  |
| AZ | VARCHAR | 0.0% | $0.00 |  |
| CA | VARCHAR | 0.0% | $0.00 |  |
| CO | VARCHAR | 0.0% | $0.00 |  |
| CT | VARCHAR | 0.0% | $0.00 |  |
| DC | VARCHAR | 0.0% | $0.00 |  |
| DE | VARCHAR | 0.0% | $0.00 |  |
| FL | VARCHAR | 0.0% | $0.00 |  |
| GA | VARCHAR | 0.0% | $0.00 |  |
| IA | VARCHAR | 0.0% | $0.00 |  |
| ID | VARCHAR | 0.0% | $0.00 |  |
| IL | VARCHAR | 0.0% | $0.00 |  |
| IN | VARCHAR | 0.0% | $0.00 |  |
| KS | VARCHAR | 0.0% | $0.00 |  |
| KY | VARCHAR | 0.0% | $0.00 |  |
| LA | VARCHAR | 0.0% | $0.00 |  |
| MA | VARCHAR | 0.0% | $0.00 |  |
| MD | VARCHAR | 0.0% | $0.00 |  |
| ME | VARCHAR | 0.0% | $0.00 |  |
| MI | VARCHAR | 0.0% | $0.00 |  |
| MN | VARCHAR | 0.0% | $0.00 |  |
| MO | VARCHAR | 0.0% | $0.00 |  |
| MS | VARCHAR | 0.0% | $0.00 |  |
| MT | VARCHAR | 0.0% | $0.00 |  |
| NC | VARCHAR | 0.0% | $0.00 |  |
| ND | VARCHAR | 0.0% | $0.00 |  |
| NE | VARCHAR | 0.0% | $0.00 |  |
| NH | VARCHAR | 0.0% | $0.00 |  |
| NJ | VARCHAR | 0.0% | $0.00 |  |
| NM | VARCHAR | 0.0% | $0.00 |  |
| NV | VARCHAR | 0.0% | $0.00 |  |
| NY | VARCHAR | 0.0% | $0.00 |  |
| OH | VARCHAR | 0.0% | $0.00 |  |
| OK | VARCHAR | 0.0% | $0.00 |  |
| OR | VARCHAR | 0.0% | $0.00 |  |
| PA | VARCHAR | 0.0% | $0.00 |  |
| RI | VARCHAR | 0.0% | $0.00 |  |
| SC | VARCHAR | 0.0% | $0.00 |  |
| SD | VARCHAR | 0.0% | $0.00 |  |
| TN | VARCHAR | 0.0% | $0.00 |  |
| TX | VARCHAR | 0.0% | $0.00 |  |
| UT | VARCHAR | 0.0% | $0.00 |  |
| VA | VARCHAR | 0.0% | $0.00 |  |
| VT | VARCHAR | 0.0% | $0.00 |  |
| WA | VARCHAR | 0.0% | $0.00 |  |
| WI | VARCHAR | 0.0% | $0.00 |  |
| WV | VARCHAR | 0.0% | $0.00 |  |
| WY | VARCHAR | 0.0% | $0.00 |  |
| AK | VARCHAR | 0.0% | $0.00 |  |
| HI | VARCHAR | 0.0% | $0.00 |  |
| PR | VARCHAR | 0.0% | $0.00 |  |
| VI | VARCHAR | 0.0% | $0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME15-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2015_July.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme15_c_2859f2212b83_5

DME15-C / DMEPEN_JAN_V1110.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| YEAR | VARCHAR | 0.0% | 2015 |  |
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Modifier 1 | VARCHAR | 0.0% |  |  |
| Modifier 2 | VARCHAR | 0.0% |  |  |
| National Fee Schedule | VARCHAR | 0.0% | $0.57 |  |
| Short Descriptor | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME15-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN_V1110.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme15_d_88ffa76413ab_1

DME15-D / DME2015_October.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,889

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL | VARCHAR | 0.0% | 0.00 |  |
| AR | VARCHAR | 0.0% | 0.00 |  |
| AZ | VARCHAR | 0.0% | 0.00 |  |
| CA | VARCHAR | 0.0% | 0.00 |  |
| CO | VARCHAR | 0.0% | 0.00 |  |
| CT | VARCHAR | 0.0% | 0.00 |  |
| DC | VARCHAR | 0.0% | 0.00 |  |
| DE | VARCHAR | 0.0% | 0.00 |  |
| FL | VARCHAR | 0.0% | 0.00 |  |
| GA | VARCHAR | 0.0% | 0.00 |  |
| IA | VARCHAR | 0.0% | 0.00 |  |
| ID | VARCHAR | 0.0% | 0.00 |  |
| IL | VARCHAR | 0.0% | 0.00 |  |
| IN | VARCHAR | 0.0% | 0.00 |  |
| KS | VARCHAR | 0.0% | 0.00 |  |
| KY | VARCHAR | 0.0% | 0.00 |  |
| LA | VARCHAR | 0.0% | 0.00 |  |
| MA | VARCHAR | 0.0% | 0.00 |  |
| MD | VARCHAR | 0.0% | 0.00 |  |
| ME | VARCHAR | 0.0% | 0.00 |  |
| MI | VARCHAR | 0.0% | 0.00 |  |
| MN | VARCHAR | 0.0% | 0.00 |  |
| MO | VARCHAR | 0.0% | 0.00 |  |
| MS | VARCHAR | 0.0% | 0.00 |  |
| MT | VARCHAR | 0.0% | 0.00 |  |
| NC | VARCHAR | 0.0% | 0.00 |  |
| ND | VARCHAR | 0.0% | 0.00 |  |
| NE | VARCHAR | 0.0% | 0.00 |  |
| NH | VARCHAR | 0.0% | 0.00 |  |
| NJ | VARCHAR | 0.0% | 0.00 |  |
| NM | VARCHAR | 0.0% | 0.00 |  |
| NV | VARCHAR | 0.0% | 0.00 |  |
| NY | VARCHAR | 0.0% | 0.00 |  |
| OH | VARCHAR | 0.0% | 0.00 |  |
| OK | VARCHAR | 0.0% | 0.00 |  |
| OR | VARCHAR | 0.0% | 0.00 |  |
| PA | VARCHAR | 0.0% | 0.00 |  |
| RI | VARCHAR | 0.0% | 0.00 |  |
| SC | VARCHAR | 0.0% | 0.00 |  |
| SD | VARCHAR | 0.0% | 0.00 |  |
| TN | VARCHAR | 0.0% | 0.00 |  |
| TX | VARCHAR | 0.0% | 0.00 |  |
| UT | VARCHAR | 0.0% | 0.00 |  |
| VA | VARCHAR | 0.0% | 0.00 |  |
| VT | VARCHAR | 0.0% | 0.00 |  |
| WA | VARCHAR | 0.0% | 0.00 |  |
| WI | VARCHAR | 0.0% | 0.00 |  |
| WV | VARCHAR | 0.0% | 0.00 |  |
| WY | VARCHAR | 0.0% | 0.00 |  |
| AK | VARCHAR | 0.0% | 0.00 |  |
| HI | VARCHAR | 0.0% | 0.00 |  |
| PR | VARCHAR | 0.0% | 0.00 |  |
| VI | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME15-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2015_October.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme16_a_55e0cfbc4c53_10

DME16-A / DMERuralZIP_Q12016_V1123.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,283

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201601 |  |
| source_edition | VARCHAR | 0.0% | DME16-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZIP_Q12016_V1123.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme16_a_55e0cfbc4c53_2

DME16-A / DME2016_JAN_V1208.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,888

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME16-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2016_JAN_V1208.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme16_a_55e0cfbc4c53_6

DME16-A / DMEPEN_JAN_V1208.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 52

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.45 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.45 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.45 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.45 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.45 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.45 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.45 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.45 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.45 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.45 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.45 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.45 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.45 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.45 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.45 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.45 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.45 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.45 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.45 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.45 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.45 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.45 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.45 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.45 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.45 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.45 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.45 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.45 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.45 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.45 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.45 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.45 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.45 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.45 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.45 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.45 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.45 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.45 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.45 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.45 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.45 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.45 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.45 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.45 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.45 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.45 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.45 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.45 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.45 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.47 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.47 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.47 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.47 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME16-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN_V1208.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme16_c_e9d00c7f3d2f_1

DME16-C / DME PUBLIC_2016_CURES RERUN_V0426.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,184

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME16-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME PUBLIC_2016_CURES RERUN_V0426.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme16_c_e9d00c7f3d2f_5

DME16-C / DMEPEN PUBLIC_2016_CURES RERUN_V0418.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 52

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.44 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.44 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.44 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.44 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.44 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.44 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.44 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.44 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.44 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.44 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.44 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.44 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.44 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.44 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.44 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.44 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.44 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.44 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.44 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.44 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.44 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.44 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.44 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.44 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.44 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.44 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.44 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.44 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.44 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.44 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.44 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.44 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.44 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.44 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.44 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.44 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.44 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.44 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.44 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.44 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.44 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.44 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.44 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.44 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.44 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.44 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.44 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.44 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.44 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.46 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.46 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.46 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.46 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME16-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN PUBLIC_2016_CURES RERUN_V0418.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme16_c_e9d00c7f3d2f_9

DME16-C / Q 3 2016 ZIP CODE PUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,106

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201603 |  |
| source_edition | VARCHAR | 0.0% | DME16-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Q 3 2016 ZIP CODE PUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme16_d_47a7bbefd520_1

DME16-D / DME RuralZip_Q42016.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,107

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201604 |  |
| source_edition | VARCHAR | 0.0% | DME16-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME RuralZip_Q42016.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme17_a_28fa18c3615a_1

DME17-A / DME2017_JAN_12222016.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,897

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME17-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2017_JAN_12222016.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme17_a_28fa18c3615a_5

DME17-A / DMEPEN_JAN_12222016.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 45

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.31 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.31 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.31 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.30 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.32 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.31 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.30 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.30 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.31 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.31 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.31 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.32 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.31 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.31 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.31 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.31 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.31 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.31 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.30 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.31 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.31 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.31 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.31 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.31 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.32 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.31 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.31 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.31 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.31 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.30 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.31 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.30 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.30 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.31 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.31 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.30 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.30 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.31 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.31 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.31 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.31 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.31 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.32 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.31 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.31 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.30 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.31 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.31 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.32 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.35 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.35 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.35 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.35 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME17-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN_12222016.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme17_a_28fa18c3615a_9

DME17-A / DMERuralZip_Q12017_V11142017.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,013

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201701 |  |
| source_edition | VARCHAR | 0.0% | DME17-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q12017_V11142017.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme17_b_24de1983d604_3

DME17-B / DMEPOS_Public_V0223_V2.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,906

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME17-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Public_V0223_V2.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme17_b_24de1983d604_6

DME17-B / DMERuralZip_Q22017.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,012

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201702 |  |
| source_edition | VARCHAR | 0.0% | DME17-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q22017.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme17_c_e69da070eef8_1

DME17-C / DME2017_JUL_V0620.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,910

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME17-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2017_JUL_V0620.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme17_c_e69da070eef8_6

DME17-C / DMERuralZip_Q32017.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,005

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201703 |  |
| source_edition | VARCHAR | 0.0% | DME17-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q32017.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme17_d_f9d2f243cd11_2

DME17-D / DMEPOS_OCT.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,909

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME17-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_OCT.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme17_d_f9d2f243cd11_6

DME17-D / DMERuralZip_Q42017.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,998

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201704 |  |
| source_edition | VARCHAR | 0.0% | DME17-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q42017.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme18_a_4c67d09b48a7_2

DME18-A / DMEPEN_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 45

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.31 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.31 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.31 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.30 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.32 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.31 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.30 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.30 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.31 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.31 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.31 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.32 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.31 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.31 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.31 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.31 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.31 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.31 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.30 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.31 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.31 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.31 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.31 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.31 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.32 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.31 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.31 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.31 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.31 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.30 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.31 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.30 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.30 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.31 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.31 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.30 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.30 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.31 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.31 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.31 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.31 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.31 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.32 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.31 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.31 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.30 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.31 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.31 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.32 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.35 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.35 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.35 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.35 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME18-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme18_a_4c67d09b48a7_5

DME18-A / DMEPOS_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,926

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME18-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme18_a_4c67d09b48a7_9

DME18-A / DMERuralZip_Q12018.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,984

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201801 |  |
| source_edition | VARCHAR | 0.0% | DME18-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q12018.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme18_b_7646c4c4cb2c_2

DME18-B / DMEPOS_APR.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 2,936

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME18-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_APR.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme18_b_7646c4c4cb2c_6

DME18-B / DMERuralZip_Q22018.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,984

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201802 |  |
| blank_column_4 | VARCHAR | 0.0% |  |  |
| blank_column_5 | VARCHAR | 0.0% |  |  |
| blank_column_6 | VARCHAR | 0.0% |  |  |
| blank_column_7 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME18-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q22018.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme18_c_9d16378626e3_2

DME18-C / DMEPOS_JUL.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,222

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME18-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JUL.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme18_c_9d16378626e3_6

DME18-C / DMERuralZip_Q32018.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,983

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201803 |  |
| source_edition | VARCHAR | 0.0% | DME18-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q32018.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme18_d_facd167060b9_3

DME18-D / DMERuralZip_Q42018.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,984

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201804 |  |
| source_edition | VARCHAR | 0.0% | DME18-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q42018.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme18_ifc_f6bc8efe2f54_2

DME18-IFC / DMEPOS_IFC.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,222

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME18-IFC | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_IFC.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme18_ifc_f6bc8efe2f54_6

DME18-IFC / DMERuralZip_Q22018.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,984

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201802 |  |
| blank_column_4 | VARCHAR | 0.0% |  |  |
| blank_column_5 | VARCHAR | 0.0% |  |  |
| blank_column_6 | VARCHAR | 0.0% |  |  |
| blank_column_7 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME18-IFC | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q22018.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme18_ifc_f6bc8efe2f54_9

DME18-IFC / PEN_IFC.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.46 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.46 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.46 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.46 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| blank_column_111 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME18-IFC | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | PEN_IFC.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_a_734922e75828_12

DME19-A / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.31 |  |
| Akron, OH | VARCHAR | 0.0% | 0.31 |  |
| Albany, NY | VARCHAR | 0.0% | 0.29 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.31 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.28 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.31 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.31 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.31 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.31 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.28 |  |
| Austin, TX | VARCHAR | 0.0% | 0.29 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.30 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.32 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.30 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.28 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.32 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.33 |  |
| Boston, MA | VARCHAR | 0.0% | 0.29 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.32 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.29 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.31 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.30 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.31 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.31 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.30 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.31 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.31 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.32 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.33 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.31 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.34 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.31 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.31 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.31 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.31 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.31 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.30 |  |
| Covington, KY | VARCHAR | 0.0% | 0.31 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.32 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.31 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.31 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.31 |  |
| Denver, CO | VARCHAR | 0.0% | 0.31 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.32 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.28 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.29 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.31 |  |
| Flint, MI | VARCHAR | 0.0% | 0.32 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.30 |  |
| Gary, IN | VARCHAR | 0.0% | 0.33 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.32 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.31 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.31 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.32 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.34 |  |
| Houston, TX | VARCHAR | 0.0% | 0.29 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.30 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.32 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.29 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.30 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.33 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.31 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.31 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.34 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.30 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.31 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.33 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.33 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.30 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.30 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.29 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.33 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.29 |  |
| Miami, FL | VARCHAR | 0.0% | 0.31 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.32 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.29 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.33 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.31 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.31 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.30 |  |
| North Port, FL | VARCHAR | 0.0% | 0.31 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.29 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.29 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.29 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.31 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.31 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.31 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.29 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.30 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.32 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.30 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.31 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.31 |  |
| Portland, OR | VARCHAR | 0.0% | 0.28 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.31 |  |
| Providence, RI | VARCHAR | 0.0% | 0.29 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.31 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.31 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.31 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.29 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.33 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.31 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.30 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.29 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.30 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.29 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.31 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.28 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.29 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.31 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.30 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.29 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.29 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.29 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.31 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.29 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.31 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.31 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.33 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.29 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.30 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.32 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.29 |  |
| Washington, DC | VARCHAR | 0.0% | 0.30 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.31 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.31 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.29 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.31 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME19-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_a_734922e75828_15

DME19-A / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.52 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| blank_column_11 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME19-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_a_734922e75828_18

DME19-A / Former CBA Zip Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,231

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 201901 |  |
| source_edition | VARCHAR | 0.0% | DME19-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Zip Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_a_734922e75828_2

DME19-A / DMEPEN_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.47 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.47 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.47 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.47 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME19-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_a_734922e75828_5

DME19-A / DMEPOS_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,228

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% |  |  |
| Ceiling | VARCHAR | 0.0% |  |  |
| Floor | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME19-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_a_734922e75828_9

DME19-A / DMERuralZip_Q12019.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,982

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201901 |  |
| source_edition | VARCHAR | 0.0% | DME19-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q12019.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_b_9ee9d694e356_1

DME19_B / DME19_APR.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,228

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% |  |  |
| Ceiling | VARCHAR | 0.0% |  |  |
| Floor | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME19_B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME19_APR.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_b_9ee9d694e356_12

DME19_B / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.52 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| blank_column_11 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME19_B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_b_9ee9d694e356_15

DME19_B / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,234

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 201902 |  |
| source_edition | VARCHAR | 0.0% | DME19_B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_b_9ee9d694e356_6

DME19_B / DMERuralZip_Q22019.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,879

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201902 |  |
| source_edition | VARCHAR | 0.0% | DME19_B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q22019.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_b_9ee9d694e356_9

DME19_B / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.31 |  |
| Akron, OH | VARCHAR | 0.0% | 0.31 |  |
| Albany, NY | VARCHAR | 0.0% | 0.29 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.31 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.28 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.31 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.31 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.31 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.31 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.28 |  |
| Austin, TX | VARCHAR | 0.0% | 0.29 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.30 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.32 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.30 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.28 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.32 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.33 |  |
| Boston, MA | VARCHAR | 0.0% | 0.29 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.32 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.29 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.31 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.30 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.31 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.31 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.30 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.31 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.31 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.32 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.33 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.31 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.34 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.31 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.31 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.31 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.31 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.31 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.30 |  |
| Covington, KY | VARCHAR | 0.0% | 0.31 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.32 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.31 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.31 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.31 |  |
| Denver, CO | VARCHAR | 0.0% | 0.31 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.32 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.28 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.29 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.31 |  |
| Flint, MI | VARCHAR | 0.0% | 0.32 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.30 |  |
| Gary, IN | VARCHAR | 0.0% | 0.33 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.32 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.31 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.31 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.32 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.34 |  |
| Houston, TX | VARCHAR | 0.0% | 0.29 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.30 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.32 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.29 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.30 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.33 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.31 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.31 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.34 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.30 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.31 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.33 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.33 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.30 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.30 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.29 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.33 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.29 |  |
| Miami, FL | VARCHAR | 0.0% | 0.31 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.32 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.29 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.33 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.31 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.31 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.30 |  |
| North Port, FL | VARCHAR | 0.0% | 0.31 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.29 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.29 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.29 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.31 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.31 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.31 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.29 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.30 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.32 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.30 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.31 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.31 |  |
| Portland, OR | VARCHAR | 0.0% | 0.28 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.31 |  |
| Providence, RI | VARCHAR | 0.0% | 0.29 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.31 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.31 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.31 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.29 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.33 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.31 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.30 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.29 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.30 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.29 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.31 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.28 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.29 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.31 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.30 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.29 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.29 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.29 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.31 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.29 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.31 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.31 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.33 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.29 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.30 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.32 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.29 |  |
| Washington, DC | VARCHAR | 0.0% | 0.30 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.31 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.31 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.29 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.31 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME19_B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_c_e5983de62f9d_12

DME19-C / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.52 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| blank_column_11 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME19-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_c_e5983de62f9d_15

DME19-C / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,234

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 201903 |  |
| source_edition | VARCHAR | 0.0% | DME19-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_c_e5983de62f9d_2

DME19-C / DMEPOS_JUL.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,232

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% |  |  |
| Ceiling | VARCHAR | 0.0% |  |  |
| Floor | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME19-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JUL.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_c_e5983de62f9d_6

DME19-C / DMERuralzip_Q32019.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,876

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201903 |  |
| source_edition | VARCHAR | 0.0% | DME19-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralzip_Q32019.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_c_e5983de62f9d_9

DME19-C / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.31 |  |
| Akron, OH | VARCHAR | 0.0% | 0.31 |  |
| Albany, NY | VARCHAR | 0.0% | 0.29 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.31 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.28 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.31 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.31 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.31 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.31 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.28 |  |
| Austin, TX | VARCHAR | 0.0% | 0.29 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.30 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.32 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.30 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.28 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.32 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.33 |  |
| Boston, MA | VARCHAR | 0.0% | 0.29 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.32 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.29 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.31 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.30 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.31 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.31 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.30 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.31 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.31 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.32 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.33 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.31 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.34 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.31 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.31 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.31 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.31 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.31 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.30 |  |
| Covington, KY | VARCHAR | 0.0% | 0.31 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.32 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.31 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.31 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.31 |  |
| Denver, CO | VARCHAR | 0.0% | 0.31 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.32 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.28 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.29 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.31 |  |
| Flint, MI | VARCHAR | 0.0% | 0.32 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.30 |  |
| Gary, IN | VARCHAR | 0.0% | 0.33 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.32 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.31 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.31 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.32 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.34 |  |
| Houston, TX | VARCHAR | 0.0% | 0.29 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.30 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.32 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.29 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.30 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.33 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.31 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.31 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.34 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.30 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.31 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.33 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.33 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.30 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.30 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.29 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.33 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.29 |  |
| Miami, FL | VARCHAR | 0.0% | 0.31 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.32 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.29 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.33 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.31 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.31 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.30 |  |
| North Port, FL | VARCHAR | 0.0% | 0.31 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.29 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.29 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.29 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.31 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.31 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.31 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.29 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.30 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.32 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.30 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.31 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.31 |  |
| Portland, OR | VARCHAR | 0.0% | 0.28 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.31 |  |
| Providence, RI | VARCHAR | 0.0% | 0.29 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.31 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.31 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.31 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.29 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.33 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.31 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.30 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.29 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.30 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.29 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.31 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.28 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.29 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.31 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.30 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.29 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.29 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.29 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.31 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.29 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.31 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.31 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.33 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.29 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.30 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.32 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.29 |  |
| Washington, DC | VARCHAR | 0.0% | 0.30 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.31 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.31 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.29 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.31 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME19-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_d_3dc6aab85704_12

DME19-D / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.52 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| source_edition | VARCHAR | 0.0% | DME19-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_d_3dc6aab85704_15

DME19-D / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,235

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 201904 |  |
| source_edition | VARCHAR | 0.0% | DME19-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_d_3dc6aab85704_2

DME19-D / DMEPOS_OCT.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,233

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% |  |  |
| Ceiling | VARCHAR | 0.0% |  |  |
| Floor | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME19-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_OCT.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_d_3dc6aab85704_6

DME19-D / DMERuralZip_Q42019.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,876

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201904 |  |
| source_edition | VARCHAR | 0.0% | DME19-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q42019.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme19_d_3dc6aab85704_9

DME19-D / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.31 |  |
| Akron, OH | VARCHAR | 0.0% | 0.31 |  |
| Albany, NY | VARCHAR | 0.0% | 0.29 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.31 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.28 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.31 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.31 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.31 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.31 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.28 |  |
| Austin, TX | VARCHAR | 0.0% | 0.29 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.30 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.32 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.30 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.28 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.32 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.33 |  |
| Boston, MA | VARCHAR | 0.0% | 0.29 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.32 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.29 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.31 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.30 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.31 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.31 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.30 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.31 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.31 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.32 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.33 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.31 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.34 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.31 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.31 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.31 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.31 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.31 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.30 |  |
| Covington, KY | VARCHAR | 0.0% | 0.31 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.32 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.31 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.31 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.31 |  |
| Denver, CO | VARCHAR | 0.0% | 0.31 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.32 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.28 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.29 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.31 |  |
| Flint, MI | VARCHAR | 0.0% | 0.32 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.30 |  |
| Gary, IN | VARCHAR | 0.0% | 0.33 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.32 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.31 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.31 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.32 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.34 |  |
| Houston, TX | VARCHAR | 0.0% | 0.29 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.30 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.32 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.29 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.30 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.33 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.31 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.31 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.34 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.30 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.31 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.33 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.33 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.30 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.30 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.29 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.33 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.29 |  |
| Miami, FL | VARCHAR | 0.0% | 0.31 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.32 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.29 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.33 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.31 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.31 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.30 |  |
| North Port, FL | VARCHAR | 0.0% | 0.31 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.29 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.29 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.29 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.31 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.31 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.31 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.29 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.30 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.32 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.30 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.31 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.31 |  |
| Portland, OR | VARCHAR | 0.0% | 0.28 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.31 |  |
| Providence, RI | VARCHAR | 0.0% | 0.29 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.31 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.31 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.31 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.29 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.33 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.31 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.30 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.29 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.30 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.29 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.31 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.28 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.29 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.31 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.30 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.29 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.29 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.29 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.31 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.29 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.31 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.31 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.33 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.29 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.30 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.32 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.29 |  |
| Washington, DC | VARCHAR | 0.0% | 0.30 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.31 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.31 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.29 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.31 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME19-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_a_42ed9fa0a608_12

DME20-A / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.31 |  |
| Akron, OH | VARCHAR | 0.0% | 0.31 |  |
| Albany, NY | VARCHAR | 0.0% | 0.29 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.31 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.28 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.31 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.31 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.31 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.31 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.28 |  |
| Austin, TX | VARCHAR | 0.0% | 0.29 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.30 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.33 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.30 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.28 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.33 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.34 |  |
| Boston, MA | VARCHAR | 0.0% | 0.29 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.33 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.29 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.31 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.30 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.31 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.31 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.30 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.31 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.31 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.33 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.34 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.31 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.35 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.31 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.31 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.31 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.31 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.31 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.30 |  |
| Covington, KY | VARCHAR | 0.0% | 0.31 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.33 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.31 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.31 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.31 |  |
| Denver, CO | VARCHAR | 0.0% | 0.31 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.33 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.28 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.29 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.31 |  |
| Flint, MI | VARCHAR | 0.0% | 0.33 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.30 |  |
| Gary, IN | VARCHAR | 0.0% | 0.34 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.33 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.31 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.31 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.33 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.35 |  |
| Houston, TX | VARCHAR | 0.0% | 0.29 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.30 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.33 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.29 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.30 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.34 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.31 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.31 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.35 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.30 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.31 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.34 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.34 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.30 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.30 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.29 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.34 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.29 |  |
| Miami, FL | VARCHAR | 0.0% | 0.31 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.33 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.29 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.34 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.31 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.31 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.30 |  |
| North Port, FL | VARCHAR | 0.0% | 0.31 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.29 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.29 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.29 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.31 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.31 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.31 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.29 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.30 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.33 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.30 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.31 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.31 |  |
| Portland, OR | VARCHAR | 0.0% | 0.28 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.31 |  |
| Providence, RI | VARCHAR | 0.0% | 0.29 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.31 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.31 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.31 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.29 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.34 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.31 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.30 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.29 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.30 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.29 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.31 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.28 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.29 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.31 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.30 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.29 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.29 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.29 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.31 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.29 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.31 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.31 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.34 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.29 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.30 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.33 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.29 |  |
| Washington, DC | VARCHAR | 0.0% | 0.30 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.31 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.31 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.29 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.31 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME20-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_a_42ed9fa0a608_15

DME20-A / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.54 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| blank_column_11 | VARCHAR | 0.0% |  |  |
| blank_column_12 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME20-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_a_42ed9fa0a608_18

DME20-A / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,235

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202001 |  |
| source_edition | VARCHAR | 0.0% | DME20-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_a_42ed9fa0a608_2

DME20-A / DMEPEN_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.47 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.47 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.47 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.47 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME20-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_a_42ed9fa0a608_5

DME20-A / DMEPOS_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,233

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% |  |  |
| Ceiling | VARCHAR | 0.0% |  |  |
| Floor | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME20-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_a_42ed9fa0a608_9

DME20-A / DMERuralZip_Q12020.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,874

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202001 |  |
| source_edition | VARCHAR | 0.0% | DME20-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q12020.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_b_3737eb027869_12

DME20-B / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,235

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202002 |  |
| source_edition | VARCHAR | 0.0% | DME20-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_b_3737eb027869_3

DME20-B / DMERuralZip_Q22020.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,874

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202002 |  |
| source_edition | VARCHAR | 0.0% | DME20-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q22020.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_b_3737eb027869_6

DME20-B / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.31 |  |
| Akron, OH | VARCHAR | 0.0% | 0.31 |  |
| Albany, NY | VARCHAR | 0.0% | 0.29 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.31 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.28 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.31 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.31 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.31 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.31 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.28 |  |
| Austin, TX | VARCHAR | 0.0% | 0.29 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.30 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.33 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.30 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.28 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.33 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.34 |  |
| Boston, MA | VARCHAR | 0.0% | 0.29 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.33 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.29 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.31 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.30 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.31 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.31 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.30 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.31 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.31 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.33 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.34 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.31 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.35 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.31 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.31 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.31 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.31 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.31 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.30 |  |
| Covington, KY | VARCHAR | 0.0% | 0.31 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.33 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.31 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.31 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.31 |  |
| Denver, CO | VARCHAR | 0.0% | 0.31 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.33 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.28 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.29 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.31 |  |
| Flint, MI | VARCHAR | 0.0% | 0.33 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.30 |  |
| Gary, IN | VARCHAR | 0.0% | 0.34 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.33 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.31 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.31 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.33 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.35 |  |
| Houston, TX | VARCHAR | 0.0% | 0.29 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.30 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.33 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.29 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.30 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.34 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.31 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.31 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.35 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.30 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.31 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.34 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.34 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.30 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.30 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.29 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.34 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.29 |  |
| Miami, FL | VARCHAR | 0.0% | 0.31 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.33 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.29 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.34 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.31 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.31 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.30 |  |
| North Port, FL | VARCHAR | 0.0% | 0.31 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.29 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.29 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.29 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.31 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.31 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.31 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.29 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.30 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.33 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.30 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.31 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.31 |  |
| Portland, OR | VARCHAR | 0.0% | 0.28 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.31 |  |
| Providence, RI | VARCHAR | 0.0% | 0.29 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.31 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.31 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.31 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.29 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.34 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.31 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.30 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.29 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.30 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.29 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.31 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.28 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.29 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.31 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.30 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.29 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.29 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.29 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.31 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.29 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.31 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.31 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.34 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.29 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.30 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.33 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.29 |  |
| Washington, DC | VARCHAR | 0.0% | 0.30 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.31 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.31 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.29 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.31 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME20-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_b_3737eb027869_9

DME20-B / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.54 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME20-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_c_89a13b89f01f_12

DME20-C / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.31 |  |
| Akron, OH | VARCHAR | 0.0% | 0.31 |  |
| Albany, NY | VARCHAR | 0.0% | 0.29 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.31 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.28 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.31 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.31 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.31 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.31 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.28 |  |
| Austin, TX | VARCHAR | 0.0% | 0.29 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.30 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.33 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.30 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.28 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.33 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.34 |  |
| Boston, MA | VARCHAR | 0.0% | 0.29 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.33 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.29 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.31 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.30 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.31 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.31 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.30 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.31 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.31 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.33 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.34 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.31 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.35 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.31 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.31 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.31 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.31 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.31 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.30 |  |
| Covington, KY | VARCHAR | 0.0% | 0.31 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.33 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.31 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.31 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.31 |  |
| Denver, CO | VARCHAR | 0.0% | 0.31 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.33 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.28 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.29 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.31 |  |
| Flint, MI | VARCHAR | 0.0% | 0.33 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.30 |  |
| Gary, IN | VARCHAR | 0.0% | 0.34 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.33 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.31 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.31 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.33 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.35 |  |
| Houston, TX | VARCHAR | 0.0% | 0.29 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.30 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.33 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.29 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.30 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.34 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.31 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.31 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.35 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.30 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.31 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.34 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.34 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.30 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.30 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.29 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.34 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.29 |  |
| Miami, FL | VARCHAR | 0.0% | 0.31 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.33 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.29 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.34 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.31 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.31 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.30 |  |
| North Port, FL | VARCHAR | 0.0% | 0.31 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.29 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.29 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.29 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.31 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.31 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.31 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.29 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.30 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.33 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.30 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.31 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.31 |  |
| Portland, OR | VARCHAR | 0.0% | 0.28 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.31 |  |
| Providence, RI | VARCHAR | 0.0% | 0.29 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.31 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.31 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.31 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.29 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.34 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.31 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.30 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.29 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.30 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.29 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.31 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.28 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.29 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.31 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.30 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.29 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.29 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.29 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.31 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.29 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.31 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.31 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.34 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.29 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.30 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.33 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.29 |  |
| Washington, DC | VARCHAR | 0.0% | 0.30 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.31 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.31 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.29 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.31 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME20-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_c_89a13b89f01f_15

DME20-C / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.54 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME20-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_c_89a13b89f01f_18

DME20-C / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,235

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202003 |  |
| source_edition | VARCHAR | 0.0% | DME20-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_c_89a13b89f01f_2

DME20-C / DMEPEN20_JUL.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 49

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.38 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.38 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.38 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.38 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.39 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.39 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.38 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.38 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.38 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.38 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.38 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.39 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.38 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.38 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.38 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.38 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.38 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.39 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.38 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.39 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.38 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.38 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.38 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.38 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.39 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.38 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.38 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.38 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.39 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.38 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.38 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.38 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.38 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.38 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.38 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.38 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.38 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.39 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.38 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.38 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.38 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.38 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.39 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.38 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.39 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.38 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.38 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.38 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.39 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.47 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.47 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.47 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.47 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME20-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN20_JUL.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_c_89a13b89f01f_5

DME20-C / DMEPOS20_JUL.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,339

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% |  |  |
| Ceiling | VARCHAR | 0.0% |  |  |
| Floor | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME20-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS20_JUL.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_c_89a13b89f01f_9

DME20-C / DMERuralZip_Q32020.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,872

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202003 |  |
| source_edition | VARCHAR | 0.0% | DME20-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q32020.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_cares_36bc2f19b2df_12

DME20-CARES / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.31 |  |
| Akron, OH | VARCHAR | 0.0% | 0.31 |  |
| Albany, NY | VARCHAR | 0.0% | 0.29 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.31 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.28 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.31 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.31 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.31 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.31 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.28 |  |
| Austin, TX | VARCHAR | 0.0% | 0.29 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.30 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.33 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.30 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.28 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.33 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.34 |  |
| Boston, MA | VARCHAR | 0.0% | 0.29 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.33 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.29 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.31 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.30 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.31 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.31 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.30 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.31 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.31 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.33 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.34 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.31 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.35 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.31 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.31 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.31 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.31 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.31 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.30 |  |
| Covington, KY | VARCHAR | 0.0% | 0.31 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.33 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.31 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.31 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.31 |  |
| Denver, CO | VARCHAR | 0.0% | 0.31 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.33 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.28 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.29 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.31 |  |
| Flint, MI | VARCHAR | 0.0% | 0.33 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.30 |  |
| Gary, IN | VARCHAR | 0.0% | 0.34 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.33 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.31 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.31 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.33 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.35 |  |
| Houston, TX | VARCHAR | 0.0% | 0.29 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.30 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.33 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.29 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.30 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.34 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.31 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.31 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.35 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.30 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.31 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.34 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.34 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.30 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.30 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.29 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.34 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.29 |  |
| Miami, FL | VARCHAR | 0.0% | 0.31 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.33 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.29 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.34 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.31 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.31 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.30 |  |
| North Port, FL | VARCHAR | 0.0% | 0.31 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.29 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.29 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.29 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.31 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.31 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.31 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.29 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.30 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.33 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.30 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.31 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.31 |  |
| Portland, OR | VARCHAR | 0.0% | 0.28 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.31 |  |
| Providence, RI | VARCHAR | 0.0% | 0.29 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.31 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.31 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.31 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.29 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.34 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.31 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.30 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.29 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.30 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.29 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.31 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.28 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.29 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.31 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.30 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.29 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.29 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.29 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.31 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.29 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.31 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.31 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.34 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.29 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.30 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.33 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.29 |  |
| Washington, DC | VARCHAR | 0.0% | 0.30 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.31 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.31 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.29 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.31 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME20-CARES | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_cares_36bc2f19b2df_15

DME20-CARES / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.54 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME20-CARES | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_cares_36bc2f19b2df_18

DME20-CARES / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,235

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202002 |  |
| source_edition | VARCHAR | 0.0% | DME20-CARES | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_cares_36bc2f19b2df_2

DME20-CARES / DMEPEN_CARES.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 48

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.38 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.38 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.38 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.38 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.39 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.39 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.38 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.38 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.38 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.38 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.38 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.39 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.38 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.38 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.38 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.38 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.38 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.39 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.38 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.39 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.38 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.38 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.38 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.38 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.39 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.38 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.38 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.38 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.39 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.38 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.38 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.38 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.38 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.38 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.38 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.38 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.38 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.39 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.38 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.38 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.38 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.38 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.39 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.38 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.39 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.38 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.38 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.38 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.39 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.47 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.47 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.47 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.47 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME20-CARES | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_CARES.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_cares_36bc2f19b2df_5

DME20-CARES / DMEPOS_CARES.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,233

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% |  |  |
| Ceiling | VARCHAR | 0.0% |  |  |
| Floor | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME20-CARES | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_CARES.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_cares_36bc2f19b2df_9

DME20-CARES / DMERuralZip_Q22020.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,874

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202002 |  |
| source_edition | VARCHAR | 0.0% | DME20-CARES | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q22020.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_d_3742cacffc6d_12

DME20-D / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,235

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202004 |  |
| source_edition | VARCHAR | 0.0% | DME20-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_d_3742cacffc6d_3

DME20-D / DMERuralZip_Q42020.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,869

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202004 |  |
| source_edition | VARCHAR | 0.0% | DME20-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q42020.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_d_3742cacffc6d_6

DME20-D / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.31 |  |
| Akron, OH | VARCHAR | 0.0% | 0.31 |  |
| Albany, NY | VARCHAR | 0.0% | 0.29 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.31 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.28 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.31 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.31 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.31 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.31 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.28 |  |
| Austin, TX | VARCHAR | 0.0% | 0.29 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.30 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.33 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.30 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.28 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.33 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.34 |  |
| Boston, MA | VARCHAR | 0.0% | 0.29 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.33 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.29 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.31 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.30 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.31 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.31 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.30 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.31 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.31 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.33 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.34 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.31 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.35 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.31 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.31 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.31 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.31 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.31 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.30 |  |
| Covington, KY | VARCHAR | 0.0% | 0.31 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.33 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.31 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.31 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.31 |  |
| Denver, CO | VARCHAR | 0.0% | 0.31 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.33 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.28 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.29 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.31 |  |
| Flint, MI | VARCHAR | 0.0% | 0.33 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.30 |  |
| Gary, IN | VARCHAR | 0.0% | 0.34 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.33 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.31 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.31 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.33 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.35 |  |
| Houston, TX | VARCHAR | 0.0% | 0.29 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.30 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.33 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.29 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.30 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.34 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.31 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.31 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.31 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.35 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.30 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.31 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.34 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.34 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.30 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.30 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.29 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.34 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.29 |  |
| Miami, FL | VARCHAR | 0.0% | 0.31 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.33 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.29 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.34 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.31 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.31 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.30 |  |
| North Port, FL | VARCHAR | 0.0% | 0.31 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.29 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.29 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.29 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.31 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.31 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.31 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.29 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.30 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.33 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.30 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.31 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.31 |  |
| Portland, OR | VARCHAR | 0.0% | 0.28 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.31 |  |
| Providence, RI | VARCHAR | 0.0% | 0.29 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.31 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.31 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.31 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.29 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.34 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.31 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.30 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.29 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.30 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.29 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.31 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.28 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.29 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.31 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.30 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.29 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.29 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.29 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.31 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.29 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.31 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.31 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.34 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.29 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.30 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.33 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.29 |  |
| Washington, DC | VARCHAR | 0.0% | 0.30 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.31 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.31 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.29 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.31 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME20-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme20_d_3742cacffc6d_9

DME20-D / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.54 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| source_edition | VARCHAR | 0.0% | DME20-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_a_7c87b749f39a_12

DME21-A / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.32 |  |
| Akron, OH | VARCHAR | 0.0% | 0.32 |  |
| Albany, NY | VARCHAR | 0.0% | 0.30 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.32 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.29 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.32 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.32 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.32 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.32 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.29 |  |
| Austin, TX | VARCHAR | 0.0% | 0.30 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.31 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.33 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.31 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.29 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.33 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.34 |  |
| Boston, MA | VARCHAR | 0.0% | 0.30 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.33 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.30 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.32 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.31 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.32 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.32 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.31 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.32 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.32 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.33 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.34 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.32 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.35 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.32 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.32 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.32 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.32 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.32 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.31 |  |
| Covington, KY | VARCHAR | 0.0% | 0.32 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.33 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.32 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.32 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.32 |  |
| Denver, CO | VARCHAR | 0.0% | 0.32 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.33 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.29 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.30 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.32 |  |
| Flint, MI | VARCHAR | 0.0% | 0.33 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.31 |  |
| Gary, IN | VARCHAR | 0.0% | 0.34 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.33 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.32 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.32 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.33 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.35 |  |
| Houston, TX | VARCHAR | 0.0% | 0.30 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.31 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.33 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.30 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.31 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.34 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.32 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.32 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.32 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.32 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.35 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.31 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.32 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.34 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.34 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.31 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.31 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.30 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.34 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.30 |  |
| Miami, FL | VARCHAR | 0.0% | 0.32 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.33 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.30 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.34 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.32 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.32 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.31 |  |
| North Port, FL | VARCHAR | 0.0% | 0.32 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.30 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.30 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.30 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.32 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.32 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.32 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.30 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.31 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.33 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.31 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.32 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.32 |  |
| Portland, OR | VARCHAR | 0.0% | 0.29 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.32 |  |
| Providence, RI | VARCHAR | 0.0% | 0.30 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.32 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.32 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.32 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.30 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.34 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.32 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.31 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.30 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.31 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.30 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.32 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.29 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.30 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.32 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.31 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.30 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.30 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.30 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.32 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.30 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.32 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.32 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.34 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.30 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.31 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.33 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.30 |  |
| Washington, DC | VARCHAR | 0.0% | 0.31 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.32 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.32 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.30 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.32 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME21-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_a_7c87b749f39a_15

DME21-A / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.54 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| blank_column_11 | VARCHAR | 0.0% |  |  |
| blank_column_12 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME21-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_a_7c87b749f39a_18

DME21-A / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,099

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202101 |  |
| source_edition | VARCHAR | 0.0% | DME21-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_a_7c87b749f39a_2

DME21-A / DMEPEN_Jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 49

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.38 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.38 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.38 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.38 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.39 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.38 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.38 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.38 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.38 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.38 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.38 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.39 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.38 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.38 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.38 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.38 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.38 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.38 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.38 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.38 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.38 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.38 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.38 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.38 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.39 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.38 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.38 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.38 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.38 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.38 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.38 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.38 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.38 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.38 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.38 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.38 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.38 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.38 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.38 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.38 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.38 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.38 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.39 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.38 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.38 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.38 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.38 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.38 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.39 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.48 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.48 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.48 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.48 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME21-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_Jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_a_7c87b749f39a_5

DME21-A / DMEPOS_Jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,336

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME21-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_a_7c87b749f39a_9

DME21-A / DMERuralZip_Q12021.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,863

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202101 |  |
| source_edition | VARCHAR | 0.0% | DME21-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q12021.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_b_4df6d28cae26_1

DME21-B / DMEPEN_Apr.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 49

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.39 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.39 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.38 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.38 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.39 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.39 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.38 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.38 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.39 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.39 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.38 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.39 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.39 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.39 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.38 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.39 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.39 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.39 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.38 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.39 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.39 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.38 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.38 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.39 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.39 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.39 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.38 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.38 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.39 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.38 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.38 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.38 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.38 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.39 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.38 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.38 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.38 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.39 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.39 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.38 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.39 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.38 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.39 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.39 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.39 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.38 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.39 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.39 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.39 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.48 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.48 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.48 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.48 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME21-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_Apr.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_b_4df6d28cae26_10

DME21-B / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.32 |  |
| Akron, OH | VARCHAR | 0.0% | 0.32 |  |
| Albany, NY | VARCHAR | 0.0% | 0.30 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.32 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.29 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.32 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.32 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.32 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.32 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.29 |  |
| Austin, TX | VARCHAR | 0.0% | 0.30 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.31 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.33 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.31 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.29 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.33 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.34 |  |
| Boston, MA | VARCHAR | 0.0% | 0.30 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.33 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.30 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.32 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.31 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.32 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.32 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.31 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.32 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.32 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.33 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.34 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.32 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.35 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.32 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.32 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.32 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.32 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.32 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.31 |  |
| Covington, KY | VARCHAR | 0.0% | 0.32 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.33 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.32 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.32 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.32 |  |
| Denver, CO | VARCHAR | 0.0% | 0.32 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.33 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.29 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.30 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.32 |  |
| Flint, MI | VARCHAR | 0.0% | 0.33 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.31 |  |
| Gary, IN | VARCHAR | 0.0% | 0.34 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.33 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.32 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.32 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.33 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.35 |  |
| Houston, TX | VARCHAR | 0.0% | 0.30 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.31 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.33 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.30 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.31 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.34 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.32 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.32 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.32 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.32 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.35 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.31 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.32 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.34 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.34 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.31 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.31 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.30 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.34 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.30 |  |
| Miami, FL | VARCHAR | 0.0% | 0.32 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.33 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.30 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.34 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.32 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.32 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.31 |  |
| North Port, FL | VARCHAR | 0.0% | 0.32 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.30 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.30 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.30 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.32 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.32 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.32 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.30 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.31 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.33 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.31 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.32 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.32 |  |
| Portland, OR | VARCHAR | 0.0% | 0.29 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.32 |  |
| Providence, RI | VARCHAR | 0.0% | 0.30 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.32 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.32 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.32 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.30 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.34 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.32 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.31 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.30 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.31 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.30 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.32 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.29 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.30 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.32 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.31 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.30 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.30 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.30 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.32 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.30 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.32 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.32 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.34 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.30 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.31 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.33 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.30 |  |
| Washington, DC | VARCHAR | 0.0% | 0.31 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.32 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.32 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.30 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.32 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME21-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_b_4df6d28cae26_13

DME21-B / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.54 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME21-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_b_4df6d28cae26_16

DME21-B / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,101

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202102 |  |
| source_edition | VARCHAR | 0.0% | DME21-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_b_4df6d28cae26_4

DME21-B / DMEPOS_Apr.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,336

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME21-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Apr.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_b_4df6d28cae26_7

DME21-B / DMERuralZip_Q22021.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,860

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202102 |  |
| source_edition | VARCHAR | 0.0% | DME21-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q22021.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_d_c7143ed0d8b7_12

DME21-D / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.54 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME21-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_d_c7143ed0d8b7_15

DME21-D / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,101

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202104 |  |
| source_edition | VARCHAR | 0.0% | DME21-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_d_c7143ed0d8b7_2

DME21-D / DMEPOS_Oct.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,336

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME21-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Oct.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_d_c7143ed0d8b7_6

DME21-D / DMERuralZip_Q42021.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,861

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202104 |  |
| source_edition | VARCHAR | 0.0% | DME21-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q42021.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme21_d_c7143ed0d8b7_9

DME21-D / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.32 |  |
| Akron, OH | VARCHAR | 0.0% | 0.32 |  |
| Albany, NY | VARCHAR | 0.0% | 0.30 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.32 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.29 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.32 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.32 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.32 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.32 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.29 |  |
| Austin, TX | VARCHAR | 0.0% | 0.30 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.31 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.33 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.31 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.29 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.33 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.34 |  |
| Boston, MA | VARCHAR | 0.0% | 0.30 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.33 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.30 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.32 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.31 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.32 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.32 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.31 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.32 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.32 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.33 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.34 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.32 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.35 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.32 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.32 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.32 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.32 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.32 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.31 |  |
| Covington, KY | VARCHAR | 0.0% | 0.32 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.33 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.32 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.32 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.32 |  |
| Denver, CO | VARCHAR | 0.0% | 0.32 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.33 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.29 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.30 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.32 |  |
| Flint, MI | VARCHAR | 0.0% | 0.33 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.31 |  |
| Gary, IN | VARCHAR | 0.0% | 0.34 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.33 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.32 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.32 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.33 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.35 |  |
| Houston, TX | VARCHAR | 0.0% | 0.30 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.31 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.33 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.30 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.31 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.34 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.32 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.32 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.32 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.32 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.35 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.31 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.32 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.34 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.34 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.31 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.31 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.30 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.34 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.30 |  |
| Miami, FL | VARCHAR | 0.0% | 0.32 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.33 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.30 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.34 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.32 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.32 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.31 |  |
| North Port, FL | VARCHAR | 0.0% | 0.32 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.30 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.30 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.30 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.32 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.32 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.32 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.30 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.31 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.33 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.31 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.32 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.32 |  |
| Portland, OR | VARCHAR | 0.0% | 0.29 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.32 |  |
| Providence, RI | VARCHAR | 0.0% | 0.30 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.32 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.32 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.32 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.30 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.34 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.32 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.31 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.30 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.31 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.30 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.32 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.29 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.30 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.32 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.31 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.30 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.30 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.30 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.32 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.30 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.32 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.32 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.34 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.30 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.31 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.33 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.30 |  |
| Washington, DC | VARCHAR | 0.0% | 0.31 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.32 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.32 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.30 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.32 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME21-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_a_f0d9b2520b13_12

DME22-A / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.34 |  |
| Akron, OH | VARCHAR | 0.0% | 0.34 |  |
| Albany, NY | VARCHAR | 0.0% | 0.32 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.34 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.30 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.34 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.34 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.34 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.34 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.30 |  |
| Austin, TX | VARCHAR | 0.0% | 0.32 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.33 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.35 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.33 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.30 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.35 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.36 |  |
| Boston, MA | VARCHAR | 0.0% | 0.32 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.35 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.32 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.34 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.33 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.34 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.34 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.33 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.34 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.34 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.35 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.36 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.34 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.37 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.34 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.34 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.34 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.34 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.34 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.33 |  |
| Covington, KY | VARCHAR | 0.0% | 0.34 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.35 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.34 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.34 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.34 |  |
| Denver, CO | VARCHAR | 0.0% | 0.34 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.35 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.30 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.32 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.34 |  |
| Flint, MI | VARCHAR | 0.0% | 0.35 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.33 |  |
| Gary, IN | VARCHAR | 0.0% | 0.36 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.35 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.34 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.34 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.35 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.37 |  |
| Houston, TX | VARCHAR | 0.0% | 0.32 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.33 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.35 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.32 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.33 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.36 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.34 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.34 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.34 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.34 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.37 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.33 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.34 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.36 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.36 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.33 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.33 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.32 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.36 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.32 |  |
| Miami, FL | VARCHAR | 0.0% | 0.34 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.35 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.32 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.36 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.34 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.34 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.33 |  |
| North Port, FL | VARCHAR | 0.0% | 0.34 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.32 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.32 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.32 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.34 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.34 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.34 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.32 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.33 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.35 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.33 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.34 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.34 |  |
| Portland, OR | VARCHAR | 0.0% | 0.30 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.34 |  |
| Providence, RI | VARCHAR | 0.0% | 0.32 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.34 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.34 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.34 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.32 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.36 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.34 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.33 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.32 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.33 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.32 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.34 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.30 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.32 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.34 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.33 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.32 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.32 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.32 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.34 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.32 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.34 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.34 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.36 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.32 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.33 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.35 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.32 |  |
| Washington, DC | VARCHAR | 0.0% | 0.33 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.34 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.34 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.32 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.34 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME22-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_a_f0d9b2520b13_15

DME22-A / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.57 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| blank_column_11 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME22-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_a_f0d9b2520b13_18

DME22-A / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,101

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202201 |  |
| source_edition | VARCHAR | 0.0% | DME22-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_a_f0d9b2520b13_2

DME22-A / DMEPEN_Jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 49

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.41 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.41 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.40 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.40 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.42 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.41 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.40 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.40 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.41 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.41 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.41 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.42 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.41 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.41 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.41 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.41 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.41 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.41 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.40 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.41 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.41 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.41 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.41 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.41 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.42 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.41 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.41 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.41 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.41 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.40 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.40 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.40 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.40 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.41 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.40 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.40 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.40 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.41 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.41 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.41 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.41 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.40 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.42 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.41 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.41 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.40 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.41 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.41 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.42 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.50 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.50 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.50 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.50 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME22-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_Jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_a_f0d9b2520b13_5

DME22-A / DMEPOS_Jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,337

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME22-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_a_f0d9b2520b13_9

DME22-A / DMERuralZip_Q12022.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,859

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202201 |  |
| source_edition | VARCHAR | 0.0% | DME22-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q12022.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_b_8417dac1cd92_1

DME22-B / DMERuralZIP_Q22022.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,858

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202202 |  |
| source_edition | VARCHAR | 0.0% | DME22-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZIP_Q22022.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_b_8417dac1cd92_10

DME22-B / Former CBA Zip Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,101

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202202 |  |
| source_edition | VARCHAR | 0.0% | DME22-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Zip Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_b_8417dac1cd92_4

DME22-B / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.34 |  |
| Akron, OH | VARCHAR | 0.0% | 0.34 |  |
| Albany, NY | VARCHAR | 0.0% | 0.32 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.34 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.30 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.34 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.34 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.34 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.34 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.30 |  |
| Austin, TX | VARCHAR | 0.0% | 0.32 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.33 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.35 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.33 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.30 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.35 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.36 |  |
| Boston, MA | VARCHAR | 0.0% | 0.32 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.35 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.32 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.34 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.33 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.34 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.34 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.33 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.34 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.34 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.35 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.36 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.34 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.37 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.34 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.34 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.34 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.34 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.34 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.33 |  |
| Covington, KY | VARCHAR | 0.0% | 0.34 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.35 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.34 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.34 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.34 |  |
| Denver, CO | VARCHAR | 0.0% | 0.34 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.35 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.30 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.32 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.34 |  |
| Flint, MI | VARCHAR | 0.0% | 0.35 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.33 |  |
| Gary, IN | VARCHAR | 0.0% | 0.36 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.35 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.34 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.34 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.35 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.37 |  |
| Houston, TX | VARCHAR | 0.0% | 0.32 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.33 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.35 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.32 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.33 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.36 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.34 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.34 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.34 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.34 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.37 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.33 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.34 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.36 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.36 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.33 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.33 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.32 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.36 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.32 |  |
| Miami, FL | VARCHAR | 0.0% | 0.34 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.35 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.32 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.36 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.34 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.34 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.33 |  |
| North Port, FL | VARCHAR | 0.0% | 0.34 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.32 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.32 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.32 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.34 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.34 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.34 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.32 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.33 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.35 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.33 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.34 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.34 |  |
| Portland, OR | VARCHAR | 0.0% | 0.30 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.34 |  |
| Providence, RI | VARCHAR | 0.0% | 0.32 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.34 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.34 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.34 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.32 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.36 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.34 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.33 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.32 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.33 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.32 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.34 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.30 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.32 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.34 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.33 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.32 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.32 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.32 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.34 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.32 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.34 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.34 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.36 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.32 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.33 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.35 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.32 |  |
| Washington, DC | VARCHAR | 0.0% | 0.33 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.34 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.34 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.32 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.34 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME22-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_b_8417dac1cd92_7

DME22-B / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.57 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| blank_column_11 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME22-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_c_9f6d612cc862_1

DME22-C / DMERuralZip_Q22022.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,858

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202203 |  |
| source_edition | VARCHAR | 0.0% | DME22-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZip_Q22022.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_c_9f6d612cc862_10

DME22-C / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,108

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202203 |  |
| source_edition | VARCHAR | 0.0% | DME22-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_c_9f6d612cc862_4

DME22-C / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.34 |  |
| Akron, OH | VARCHAR | 0.0% | 0.34 |  |
| Albany, NY | VARCHAR | 0.0% | 0.32 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.34 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.30 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.34 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.34 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.34 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.34 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.30 |  |
| Austin, TX | VARCHAR | 0.0% | 0.32 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.33 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.35 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.33 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.30 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.35 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.36 |  |
| Boston, MA | VARCHAR | 0.0% | 0.32 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.35 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.32 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.34 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.33 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.34 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.34 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.33 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.34 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.34 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.35 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.36 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.34 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.37 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.34 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.34 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.34 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.34 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.34 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.33 |  |
| Covington, KY | VARCHAR | 0.0% | 0.34 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.35 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.34 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.34 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.34 |  |
| Denver, CO | VARCHAR | 0.0% | 0.34 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.35 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.30 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.32 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.34 |  |
| Flint, MI | VARCHAR | 0.0% | 0.35 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.33 |  |
| Gary, IN | VARCHAR | 0.0% | 0.36 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.35 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.34 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.34 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.35 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.37 |  |
| Houston, TX | VARCHAR | 0.0% | 0.32 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.33 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.35 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.32 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.33 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.36 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.34 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.34 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.34 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.34 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.37 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.33 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.34 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.36 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.36 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.33 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.33 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.32 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.36 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.32 |  |
| Miami, FL | VARCHAR | 0.0% | 0.34 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.35 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.32 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.36 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.34 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.34 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.33 |  |
| North Port, FL | VARCHAR | 0.0% | 0.34 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.32 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.32 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.32 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.34 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.34 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.34 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.32 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.33 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.35 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.33 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.34 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.34 |  |
| Portland, OR | VARCHAR | 0.0% | 0.30 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.34 |  |
| Providence, RI | VARCHAR | 0.0% | 0.32 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.34 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.34 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.34 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.32 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.36 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.34 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.33 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.32 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.33 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.32 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.34 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.30 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.32 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.34 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.33 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.32 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.32 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.32 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.34 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.32 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.34 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.34 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.36 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.32 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.33 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.35 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.32 |  |
| Washington, DC | VARCHAR | 0.0% | 0.33 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.34 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.34 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.32 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.34 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME22-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_c_9f6d612cc862_7

DME22-C / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.57 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| blank_column_11 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME22-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_d_47a54d24b6c1_10

DME22-D / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.57 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| blank_column_11 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME22-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_d_47a54d24b6c1_13

DME22-D / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,109

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202204 |  |
| source_edition | VARCHAR | 0.0% | DME22-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_d_47a54d24b6c1_16

DME22-D / Rural ZIP Code Quarter 4, 2022 File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,857

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202204 |  |
| source_edition | VARCHAR | 0.0% | DME22-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Rural ZIP Code Quarter 4, 2022 File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_d_47a54d24b6c1_3

DME22-D / DMEPOS_Oct.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,357

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME22-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Oct.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_d_47a54d24b6c1_7

DME22-D / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.34 |  |
| Akron, OH | VARCHAR | 0.0% | 0.34 |  |
| Albany, NY | VARCHAR | 0.0% | 0.32 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.34 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.30 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.34 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.34 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.34 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.34 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.30 |  |
| Austin, TX | VARCHAR | 0.0% | 0.32 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.33 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.35 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.33 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.30 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.35 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.36 |  |
| Boston, MA | VARCHAR | 0.0% | 0.32 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.35 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.32 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.34 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.33 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.34 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.34 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.33 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.34 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.34 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.35 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.36 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.34 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.37 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.34 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.34 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.34 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.34 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.34 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.33 |  |
| Covington, KY | VARCHAR | 0.0% | 0.34 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.35 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.34 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.34 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.34 |  |
| Denver, CO | VARCHAR | 0.0% | 0.34 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.35 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.30 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.32 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.34 |  |
| Flint, MI | VARCHAR | 0.0% | 0.35 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.33 |  |
| Gary, IN | VARCHAR | 0.0% | 0.36 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.35 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.34 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.34 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.35 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.37 |  |
| Houston, TX | VARCHAR | 0.0% | 0.32 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.33 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.35 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.32 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.33 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.36 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.34 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.34 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.34 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.34 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.37 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.33 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.34 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.36 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.36 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.33 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.33 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.32 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.36 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.32 |  |
| Miami, FL | VARCHAR | 0.0% | 0.34 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.35 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.32 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.36 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.34 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.34 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.33 |  |
| North Port, FL | VARCHAR | 0.0% | 0.34 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.32 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.32 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.32 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.34 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.34 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.34 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.32 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.33 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.35 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.33 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.34 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.34 |  |
| Portland, OR | VARCHAR | 0.0% | 0.30 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.34 |  |
| Providence, RI | VARCHAR | 0.0% | 0.32 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.34 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.34 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.34 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.32 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.36 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.34 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.33 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.32 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.33 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.32 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.34 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.30 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.32 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.34 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.33 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.32 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.32 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.32 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.34 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.32 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.34 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.34 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.36 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.32 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.33 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.35 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.32 |  |
| Washington, DC | VARCHAR | 0.0% | 0.33 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.34 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.34 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.32 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.34 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME22-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme22_r_b379da0d4de5_1

DME22-R / DMEPOS_Nov.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,357

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME22-R | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Nov.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_a_34cdbb157bf2_1

DME23-A / DME Rural Zip Code Quarter 1, 2023.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,857

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202301 |  |
| source_edition | VARCHAR | 0.0% | DME23-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural Zip Code Quarter 1, 2023.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_a_34cdbb157bf2_12

DME23-A / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.36 |  |
| Akron, OH | VARCHAR | 0.0% | 0.36 |  |
| Albany, NY | VARCHAR | 0.0% | 0.34 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.36 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.32 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.36 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.36 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.36 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.36 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.32 |  |
| Austin, TX | VARCHAR | 0.0% | 0.34 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.35 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.37 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.35 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.32 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.37 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.38 |  |
| Boston, MA | VARCHAR | 0.0% | 0.34 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.37 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.34 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.36 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.35 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.36 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.36 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.35 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.36 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.36 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.37 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.38 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.36 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.39 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.36 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.36 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.36 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.36 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.36 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.35 |  |
| Covington, KY | VARCHAR | 0.0% | 0.36 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.37 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.36 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.36 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.36 |  |
| Denver, CO | VARCHAR | 0.0% | 0.36 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.37 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.32 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.34 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.36 |  |
| Flint, MI | VARCHAR | 0.0% | 0.37 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.35 |  |
| Gary, IN | VARCHAR | 0.0% | 0.38 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.37 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.36 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.36 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.37 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.39 |  |
| Houston, TX | VARCHAR | 0.0% | 0.34 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.35 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.37 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.34 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.35 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.38 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.36 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.36 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.36 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.36 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.39 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.35 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.36 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.38 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.38 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.35 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.35 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.34 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.38 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.34 |  |
| Miami, FL | VARCHAR | 0.0% | 0.36 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.37 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.34 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.38 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.36 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.36 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.35 |  |
| North Port, FL | VARCHAR | 0.0% | 0.36 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.34 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.34 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.34 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.36 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.36 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.36 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.34 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.35 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.37 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.35 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.36 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.36 |  |
| Portland, OR | VARCHAR | 0.0% | 0.32 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.36 |  |
| Providence, RI | VARCHAR | 0.0% | 0.34 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.36 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.36 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.36 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.34 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.38 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.36 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.35 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.34 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.35 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.34 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.36 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.32 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.34 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.36 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.35 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.34 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.34 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.34 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.36 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.34 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.36 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.36 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.38 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.34 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.35 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.37 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.34 |  |
| Washington, DC | VARCHAR | 0.0% | 0.35 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.36 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.36 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.34 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.36 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME23-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_a_34cdbb157bf2_15

DME23-A / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.61 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME23-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_a_34cdbb157bf2_18

DME23-A / Former CBA ZIP Code File PUF.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,109

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202301 |  |
| source_edition | VARCHAR | 0.0% | DME23-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File PUF.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_a_34cdbb157bf2_5

DME23-A / DMEPEN_Jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 49

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.44 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.44 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.44 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.44 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.45 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.44 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.44 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.44 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.44 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.44 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.44 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.45 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.44 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.44 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.44 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.44 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.44 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.44 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.44 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.44 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.44 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.44 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.44 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.44 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.45 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.44 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.44 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.44 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.44 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.44 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.44 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.44 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.44 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.44 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.44 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.44 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.44 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.44 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.44 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.44 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.44 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.44 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.45 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.44 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.44 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.44 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.44 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.44 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.45 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.55 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.55 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.55 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.55 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME23-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_Jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_a_34cdbb157bf2_8

DME23-A / DMEPOS_Jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,357

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME23-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_b_bfc4cc5c2746_1

DME23-B / DME Rural ZIP Code Quarter 2, 2023.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,857

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202302 |  |
| source_edition | VARCHAR | 0.0% | DME23-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural ZIP Code Quarter 2, 2023.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_b_bfc4cc5c2746_12

DME23-B / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.61 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME23-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_b_bfc4cc5c2746_15

DME23-B / Former CBA ZIP code file.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,110

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202302 |  |
| source_edition | VARCHAR | 0.0% | DME23-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP code file.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_b_bfc4cc5c2746_5

DME23-B / DMEPOS_Apr.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,367

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME23-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Apr.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_b_bfc4cc5c2746_9

DME23-B / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.36 |  |
| Akron, OH | VARCHAR | 0.0% | 0.36 |  |
| Albany, NY | VARCHAR | 0.0% | 0.34 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.36 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.32 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.36 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.36 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.36 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.36 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.32 |  |
| Austin, TX | VARCHAR | 0.0% | 0.34 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.35 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.37 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.35 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.32 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.37 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.38 |  |
| Boston, MA | VARCHAR | 0.0% | 0.34 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.37 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.34 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.36 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.35 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.36 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.36 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.35 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.36 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.36 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.37 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.38 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.36 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.39 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.36 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.36 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.36 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.36 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.36 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.35 |  |
| Covington, KY | VARCHAR | 0.0% | 0.36 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.37 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.36 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.36 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.36 |  |
| Denver, CO | VARCHAR | 0.0% | 0.36 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.37 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.32 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.34 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.36 |  |
| Flint, MI | VARCHAR | 0.0% | 0.37 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.35 |  |
| Gary, IN | VARCHAR | 0.0% | 0.38 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.37 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.36 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.36 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.37 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.39 |  |
| Houston, TX | VARCHAR | 0.0% | 0.34 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.35 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.37 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.34 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.35 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.38 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.36 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.36 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.36 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.36 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.39 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.35 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.36 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.38 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.38 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.35 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.35 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.34 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.38 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.34 |  |
| Miami, FL | VARCHAR | 0.0% | 0.36 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.37 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.34 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.38 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.36 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.36 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.35 |  |
| North Port, FL | VARCHAR | 0.0% | 0.36 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.34 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.34 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.34 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.36 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.36 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.36 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.34 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.35 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.37 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.35 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.36 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.36 |  |
| Portland, OR | VARCHAR | 0.0% | 0.32 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.36 |  |
| Providence, RI | VARCHAR | 0.0% | 0.34 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.36 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.36 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.36 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.34 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.38 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.36 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.35 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.34 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.35 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.34 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.36 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.32 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.34 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.36 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.35 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.34 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.34 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.34 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.36 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.34 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.36 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.36 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.38 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.34 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.35 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.37 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.34 |  |
| Washington, DC | VARCHAR | 0.0% | 0.35 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.36 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.36 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.34 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.36 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME23-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_d_2886030d7890_1

DME23-D / DME Rural ZIP Code Quarter 4, 2023.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,857

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202304 |  |
| source_edition | VARCHAR | 0.0% | DME23-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural ZIP Code Quarter 4, 2023.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_d_2886030d7890_12

DME23-D / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.61 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| source_edition | VARCHAR | 0.0% | DME23-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_d_2886030d7890_15

DME23-D / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,111

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202304 |  |
| source_edition | VARCHAR | 0.0% | DME23-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_d_2886030d7890_5

DME23-D / DMEPOS_OCT.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,372

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME23-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_OCT.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23_d_2886030d7890_9

DME23-D / Former CBA Fee schedule.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.36 |  |
| Akron, OH | VARCHAR | 0.0% | 0.36 |  |
| Albany, NY | VARCHAR | 0.0% | 0.34 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.36 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.32 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.36 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.36 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.36 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.36 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.32 |  |
| Austin, TX | VARCHAR | 0.0% | 0.34 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.35 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.37 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.35 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.32 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.37 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.38 |  |
| Boston, MA | VARCHAR | 0.0% | 0.34 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.37 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.34 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.36 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.35 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.36 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.36 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.35 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.36 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.36 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.37 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.38 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.36 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.39 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.36 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.36 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.36 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.36 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.36 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.35 |  |
| Covington, KY | VARCHAR | 0.0% | 0.36 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.37 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.36 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.36 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.36 |  |
| Denver, CO | VARCHAR | 0.0% | 0.36 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.37 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.32 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.34 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.36 |  |
| Flint, MI | VARCHAR | 0.0% | 0.37 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.35 |  |
| Gary, IN | VARCHAR | 0.0% | 0.38 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.37 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.36 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.36 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.37 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.39 |  |
| Houston, TX | VARCHAR | 0.0% | 0.34 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.35 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.37 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.34 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.35 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.38 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.36 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.36 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.36 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.36 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.39 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.35 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.36 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.38 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.38 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.35 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.35 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.34 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.38 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.34 |  |
| Miami, FL | VARCHAR | 0.0% | 0.36 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.37 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.34 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.38 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.36 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.36 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.35 |  |
| North Port, FL | VARCHAR | 0.0% | 0.36 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.34 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.34 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.34 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.36 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.36 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.36 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.34 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.35 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.37 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.35 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.36 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.36 |  |
| Portland, OR | VARCHAR | 0.0% | 0.32 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.36 |  |
| Providence, RI | VARCHAR | 0.0% | 0.34 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.36 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.36 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.36 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.34 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.38 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.36 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.35 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.34 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.35 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.34 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.36 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.32 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.34 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.36 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.35 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.34 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.34 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.34 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.36 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.34 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.36 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.36 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.38 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.34 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.35 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.37 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.34 |  |
| Washington, DC | VARCHAR | 0.0% | 0.35 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.36 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.36 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.34 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.36 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME23-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee schedule.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23c_882ba67288b4_1

DME23C / DME Rural ZIP Code Quarter 3, 2023.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,858

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202303 |  |
| source_edition | VARCHAR | 0.0% | DME23C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural ZIP Code Quarter 3, 2023.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23c_882ba67288b4_10

DME23C / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,110

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202303 |  |
| source_edition | VARCHAR | 0.0% | DME23C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23c_882ba67288b4_4

DME23C / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 591

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.36 |  |
| Akron, OH | VARCHAR | 0.0% | 0.36 |  |
| Albany, NY | VARCHAR | 0.0% | 0.34 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.36 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.32 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.36 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.36 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.36 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.36 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.32 |  |
| Austin, TX | VARCHAR | 0.0% | 0.34 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.35 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.37 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.35 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.32 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.37 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.38 |  |
| Boston, MA | VARCHAR | 0.0% | 0.34 |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.37 |  |
| Bristol County, MA | VARCHAR | 0.0% | 0.34 |  |
| Bronx, NY | VARCHAR | 0.0% | 0.36 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.35 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.36 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.36 |  |
| Cape Coral, FL | VARCHAR | 0.0% | 0.35 |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.36 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.36 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.37 |  |
| Chattanooga, TN | VARCHAR | 0.0% | 0.38 |  |
| Chester County, SC | VARCHAR | 0.0% | 0.36 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.39 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.36 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.36 |  |
| Colorado Springs, CO | VARCHAR | 0.0% | 0.36 |  |
| Columbia, SC | VARCHAR | 0.0% | 0.36 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.36 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.35 |  |
| Covington, KY | VARCHAR | 0.0% | 0.36 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.37 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.36 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.36 |  |
| Deltona, FL | VARCHAR | 0.0% | 0.36 |  |
| Denver, CO | VARCHAR | 0.0% | 0.36 |  |
| Detroit, MI | VARCHAR | 0.0% | 0.37 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.32 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.34 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.36 |  |
| Flint, MI | VARCHAR | 0.0% | 0.37 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.35 |  |
| Gary, IN | VARCHAR | 0.0% | 0.38 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.37 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.36 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.36 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.37 |  |
| Honolulu, HI | VARCHAR | 0.0% | 0.39 |  |
| Houston, TX | VARCHAR | 0.0% | 0.34 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.35 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.37 |  |
| Jackson, MS | VARCHAR | 0.0% | 0.34 |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.35 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.38 |  |
| Jersey City, NJ | VARCHAR | 0.0% | 0.36 |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.36 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.36 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.36 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.39 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.35 |  |
| Lakeland, FL | VARCHAR | 0.0% | 0.36 |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.38 |  |
| Little Rock, AR | VARCHAR | 0.0% | 0.38 |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.35 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.35 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.34 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.38 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.34 |  |
| Miami, FL | VARCHAR | 0.0% | 0.36 |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.37 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.34 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.38 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.36 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.36 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.35 |  |
| North Port, FL | VARCHAR | 0.0% | 0.36 |  |
| Ocala, FL | VARCHAR | 0.0% | 0.34 |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.34 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.34 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.36 |  |
| Orlando, FL | VARCHAR | 0.0% | 0.36 |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.36 |  |
| Palm Bay, FL | VARCHAR | 0.0% | 0.34 |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.35 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.37 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.35 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.36 |  |
| Port Chester, NY | VARCHAR | 0.0% | 0.36 |  |
| Portland, OR | VARCHAR | 0.0% | 0.32 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.36 |  |
| Providence, RI | VARCHAR | 0.0% | 0.34 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.36 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.36 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.36 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.34 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.38 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.36 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.35 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.34 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.35 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.34 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.36 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.32 |  |
| Seattle, WA | VARCHAR | 0.0% | 0.34 |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.36 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.35 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.34 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.34 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.34 |  |
| Suffolk County, NY | VARCHAR | 0.0% | 0.36 |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.34 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.36 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.36 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.38 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.34 |  |
| Vancouver, WA | VARCHAR | 0.0% | 0.35 |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.37 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.34 |  |
| Washington, DC | VARCHAR | 0.0% | 0.35 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.36 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.36 |  |
| Worcester, MA | VARCHAR | 0.0% | 0.34 |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.36 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME23C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme23c_882ba67288b4_7

DME23C / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.61 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| source_edition | VARCHAR | 0.0% | DME23C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_a_8b4c6e43ffd0_1

DME24-A / DME Rural ZIP Code Quarter 1, 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,946

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202401 |  |
| source_edition | VARCHAR | 0.0% | DME24-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural ZIP Code Quarter 1, 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_a_8b4c6e43ffd0_12

DME24-A / Former CBA Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 614

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.37 |  |
| Akron, OH | VARCHAR | 0.0% | 0.37 |  |
| Albany, NY | VARCHAR | 0.0% | 0.35 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.37 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.33 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.37 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.37 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.37 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.37 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.33 |  |
| Austin, TX | VARCHAR | 0.0% | 0.35 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.36 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.38 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.36 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.33 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.38 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.39 |  |
| Boston, MA | VARCHAR | 0.0% |                . |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.38 |  |
| Bristol County, MA | VARCHAR | 0.0% |                . |  |
| Bronx, NY | VARCHAR | 0.0% | 0.37 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.36 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.37 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.37 |  |
| Cape Coral, FL | VARCHAR | 0.0% |                . |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.37 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.37 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.38 |  |
| Chattanooga, TN | VARCHAR | 0.0% |                . |  |
| Chester County, SC | VARCHAR | 0.0% | 0.37 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.40 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.37 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.37 |  |
| Colorado Springs, CO | VARCHAR | 0.0% |                . |  |
| Columbia, SC | VARCHAR | 0.0% | 0.37 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.37 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.36 |  |
| Covington, KY | VARCHAR | 0.0% | 0.37 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.38 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.37 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.37 |  |
| Deltona, FL | VARCHAR | 0.0% |                . |  |
| Denver, CO | VARCHAR | 0.0% |                . |  |
| Detroit, MI | VARCHAR | 0.0% | 0.38 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.33 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.35 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.37 |  |
| Flint, MI | VARCHAR | 0.0% | 0.38 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.36 |  |
| Gary, IN | VARCHAR | 0.0% | 0.39 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.38 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.37 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.37 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.38 |  |
| Honolulu, HI | VARCHAR | 0.0% |                . |  |
| Houston, TX | VARCHAR | 0.0% | 0.35 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.36 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.38 |  |
| Jackson, MS | VARCHAR | 0.0% |                . |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.36 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.39 |  |
| Jersey City, NJ | VARCHAR | 0.0% |                . |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.37 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.37 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.37 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.40 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.36 |  |
| Lakeland, FL | VARCHAR | 0.0% |                . |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.39 |  |
| Little Rock, AR | VARCHAR | 0.0% |                . |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.36 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.36 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.35 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.39 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.35 |  |
| Miami, FL | VARCHAR | 0.0% |                . |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.38 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.35 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.39 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.37 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.37 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.36 |  |
| North Port, FL | VARCHAR | 0.0% |                . |  |
| Ocala, FL | VARCHAR | 0.0% |                . |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.35 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.35 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.37 |  |
| Orlando, FL | VARCHAR | 0.0% |                . |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.37 |  |
| Palm Bay, FL | VARCHAR | 0.0% |                . |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.36 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.38 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.36 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.37 |  |
| Port Chester, NY | VARCHAR | 0.0% |                . |  |
| Portland, OR | VARCHAR | 0.0% | 0.33 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.37 |  |
| Providence, RI | VARCHAR | 0.0% | 0.35 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.37 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.37 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.37 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.35 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.39 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.37 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.36 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.35 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.36 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.35 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.37 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.33 |  |
| Seattle, WA | VARCHAR | 0.0% |                . |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.37 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.36 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.35 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.35 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.35 |  |
| Suffolk County, NY | VARCHAR | 0.0% |                . |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.35 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.37 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.37 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.39 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.35 |  |
| Vancouver, WA | VARCHAR | 0.0% |                . |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.38 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.35 |  |
| Washington, DC | VARCHAR | 0.0% | 0.36 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.37 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.37 |  |
| Worcester, MA | VARCHAR | 0.0% |                . |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.37 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME24-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_a_8b4c6e43ffd0_15

DME24-A / Former CBA National Mail-Order DTS Fee Schedule File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.63 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| blank_column_10 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME24-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_a_8b4c6e43ffd0_18

DME24-A / Former CBA ZIP Code File.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,111

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202401 |  |
| source_edition | VARCHAR | 0.0% | DME24-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_a_8b4c6e43ffd0_5

DME24-A / DMEPEN_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 49

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MOD | VARCHAR | 0.0% |  |  |
| MOD2 | VARCHAR | 0.0% |  |  |
| AL(NR) | VARCHAR | 0.0% | 0.00 |  |
| AL(R) | VARCHAR | 0.0% | 0.00 |  |
| AR(NR) | VARCHAR | 0.0% | 0.00 |  |
| AR(R) | VARCHAR | 0.0% | 0.00 |  |
| AZ(NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ(R) | VARCHAR | 0.0% | 0.00 |  |
| CA(NR) | VARCHAR | 0.0% | 0.00 |  |
| CA(R) | VARCHAR | 0.0% | 0.00 |  |
| CO(NR) | VARCHAR | 0.0% | 0.00 |  |
| CO(R) | VARCHAR | 0.0% | 0.00 |  |
| CT(NR) | VARCHAR | 0.0% | 0.00 |  |
| CT(R) | VARCHAR | 0.0% | 0.00 |  |
| DC(NR) | VARCHAR | 0.0% | 0.00 |  |
| DC(R) | VARCHAR | 0.0% | 0.00 |  |
| DE(NR) | VARCHAR | 0.0% | 0.00 |  |
| DE(R) | VARCHAR | 0.0% | 0.00 |  |
| FL(NR) | VARCHAR | 0.0% | 0.00 |  |
| FL(R) | VARCHAR | 0.0% | 0.00 |  |
| GA(NR) | VARCHAR | 0.0% | 0.00 |  |
| GA(R) | VARCHAR | 0.0% | 0.00 |  |
| IA(NR) | VARCHAR | 0.0% | 0.00 |  |
| IA(R) | VARCHAR | 0.0% | 0.00 |  |
| ID(NR) | VARCHAR | 0.0% | 0.00 |  |
| ID(R) | VARCHAR | 0.0% | 0.00 |  |
| IL(NR) | VARCHAR | 0.0% | 0.00 |  |
| IL(R) | VARCHAR | 0.0% | 0.00 |  |
| IN(NR) | VARCHAR | 0.0% | 0.00 |  |
| IN(R) | VARCHAR | 0.0% | 0.00 |  |
| KS(NR) | VARCHAR | 0.0% | 0.00 |  |
| KS(R) | VARCHAR | 0.0% | 0.00 |  |
| KY(NR) | VARCHAR | 0.0% | 0.00 |  |
| KY(R) | VARCHAR | 0.0% | 0.00 |  |
| LA(NR) | VARCHAR | 0.0% | 0.00 |  |
| LA(R) | VARCHAR | 0.0% | 0.00 |  |
| MA(NR) | VARCHAR | 0.0% | 0.00 |  |
| MA(R) | VARCHAR | 0.0% | 0.00 |  |
| MD(NR) | VARCHAR | 0.0% | 0.00 |  |
| MD(R) | VARCHAR | 0.0% | 0.00 |  |
| ME(NR) | VARCHAR | 0.0% | 0.00 |  |
| ME(R) | VARCHAR | 0.0% | 0.00 |  |
| MI(NR) | VARCHAR | 0.0% | 0.00 |  |
| MI(R) | VARCHAR | 0.0% | 0.00 |  |
| MN(NR) | VARCHAR | 0.0% | 0.00 |  |
| MN(R) | VARCHAR | 0.0% | 0.00 |  |
| MO(NR) | VARCHAR | 0.0% | 0.00 |  |
| MO(R) | VARCHAR | 0.0% | 0.00 |  |
| MS(NR) | VARCHAR | 0.0% | 0.00 |  |
| MS(R) | VARCHAR | 0.0% | 0.00 |  |
| MT(NR) | VARCHAR | 0.0% | 0.00 |  |
| MT(R) | VARCHAR | 0.0% | 0.00 |  |
| NC(NR) | VARCHAR | 0.0% | 0.00 |  |
| NC(R) | VARCHAR | 0.0% | 0.00 |  |
| ND(NR) | VARCHAR | 0.0% | 0.00 |  |
| ND(R) | VARCHAR | 0.0% | 0.00 |  |
| NE(NR) | VARCHAR | 0.0% | 0.00 |  |
| NE(R) | VARCHAR | 0.0% | 0.00 |  |
| NH(NR) | VARCHAR | 0.0% | 0.00 |  |
| NH(R) | VARCHAR | 0.0% | 0.00 |  |
| NJ(NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ(R) | VARCHAR | 0.0% | 0.00 |  |
| NM(NR) | VARCHAR | 0.0% | 0.00 |  |
| NM(R) | VARCHAR | 0.0% | 0.00 |  |
| NV(NR) | VARCHAR | 0.0% | 0.00 |  |
| NV(R) | VARCHAR | 0.0% | 0.00 |  |
| NY(NR) | VARCHAR | 0.0% | 0.00 |  |
| NY(R) | VARCHAR | 0.0% | 0.00 |  |
| OH(NR) | VARCHAR | 0.0% | 0.00 |  |
| OH(R) | VARCHAR | 0.0% | 0.00 |  |
| OK(NR) | VARCHAR | 0.0% | 0.00 |  |
| OK(R) | VARCHAR | 0.0% | 0.00 |  |
| OR(NR) | VARCHAR | 0.0% | 0.00 |  |
| OR(R) | VARCHAR | 0.0% | 0.00 |  |
| PA(NR) | VARCHAR | 0.0% | 0.00 |  |
| PA(R) | VARCHAR | 0.0% | 0.00 |  |
| RI(NR) | VARCHAR | 0.0% | 0.00 |  |
| RI(R) | VARCHAR | 0.0% | 0.00 |  |
| SC(NR) | VARCHAR | 0.0% | 0.00 |  |
| SC(R) | VARCHAR | 0.0% | 0.00 |  |
| SD(NR) | VARCHAR | 0.0% | 0.00 |  |
| SD(R) | VARCHAR | 0.0% | 0.00 |  |
| TN(NR) | VARCHAR | 0.0% | 0.00 |  |
| TN(R) | VARCHAR | 0.0% | 0.00 |  |
| TX(NR) | VARCHAR | 0.0% | 0.00 |  |
| TX(R) | VARCHAR | 0.0% | 0.00 |  |
| UT(NR) | VARCHAR | 0.0% | 0.00 |  |
| UT(R) | VARCHAR | 0.0% | 0.00 |  |
| VA(NR) | VARCHAR | 0.0% | 0.00 |  |
| VA(R) | VARCHAR | 0.0% | 0.00 |  |
| VT(NR) | VARCHAR | 0.0% | 0.00 |  |
| VT(R) | VARCHAR | 0.0% | 0.00 |  |
| WA(NR) | VARCHAR | 0.0% | 0.00 |  |
| WA(R) | VARCHAR | 0.0% | 0.00 |  |
| WI(NR) | VARCHAR | 0.0% | 0.00 |  |
| WI(R) | VARCHAR | 0.0% | 0.00 |  |
| WV(NR) | VARCHAR | 0.0% | 0.00 |  |
| WV(R) | VARCHAR | 0.0% | 0.00 |  |
| WY(NR) | VARCHAR | 0.0% | 0.00 |  |
| WY(R) | VARCHAR | 0.0% | 0.00 |  |
| AK(NR) | VARCHAR | 0.0% | 0.56 |  |
| AK(R) | VARCHAR | 0.0% | 0.00 |  |
| HI(NR) | VARCHAR | 0.0% | 0.56 |  |
| HI(R) | VARCHAR | 0.0% | 0.00 |  |
| PR(NR) | VARCHAR | 0.0% | 0.56 |  |
| PR(R) | VARCHAR | 0.0% | 0.00 |  |
| VI(NR) | VARCHAR | 0.0% | 0.56 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Desc | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME24-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_a_8b4c6e43ffd0_8

DME24-A / DMEPOS_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,447

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME24-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_b_f45e4398b6b0_1

DME24-B / DME Rural ZIP Code Quarter 2, 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,947

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202402 |  |
| source_edition | VARCHAR | 0.0% | DME24-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural ZIP Code Quarter 2, 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_b_f45e4398b6b0_12

DME24-B / Former CBA Fee Schedule File_April 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 614

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.37 |  |
| Akron, OH | VARCHAR | 0.0% | 0.37 |  |
| Albany, NY | VARCHAR | 0.0% | 0.35 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.37 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.33 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.37 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.37 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.37 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.37 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.33 |  |
| Austin, TX | VARCHAR | 0.0% | 0.35 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.36 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.38 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.36 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.33 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.38 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.39 |  |
| Boston, MA | VARCHAR | 0.0% |                . |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.38 |  |
| Bristol County, MA | VARCHAR | 0.0% |                . |  |
| Bronx, NY | VARCHAR | 0.0% | 0.37 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.36 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.37 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.37 |  |
| Cape Coral, FL | VARCHAR | 0.0% |                . |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.37 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.37 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.38 |  |
| Chattanooga, TN | VARCHAR | 0.0% |                . |  |
| Chester County, SC | VARCHAR | 0.0% | 0.37 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.40 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.37 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.37 |  |
| Colorado Springs, CO | VARCHAR | 0.0% |                . |  |
| Columbia, SC | VARCHAR | 0.0% | 0.37 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.37 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.36 |  |
| Covington, KY | VARCHAR | 0.0% | 0.37 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.38 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.37 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.37 |  |
| Deltona, FL | VARCHAR | 0.0% |                . |  |
| Denver, CO | VARCHAR | 0.0% |                . |  |
| Detroit, MI | VARCHAR | 0.0% | 0.38 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.33 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.35 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.37 |  |
| Flint, MI | VARCHAR | 0.0% | 0.38 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.36 |  |
| Gary, IN | VARCHAR | 0.0% | 0.39 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.38 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.37 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.37 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.38 |  |
| Honolulu, HI | VARCHAR | 0.0% |                . |  |
| Houston, TX | VARCHAR | 0.0% | 0.35 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.36 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.38 |  |
| Jackson, MS | VARCHAR | 0.0% |                . |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.36 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.39 |  |
| Jersey City, NJ | VARCHAR | 0.0% |                . |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.37 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.37 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.37 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.40 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.36 |  |
| Lakeland, FL | VARCHAR | 0.0% |                . |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.39 |  |
| Little Rock, AR | VARCHAR | 0.0% |                . |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.36 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.36 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.35 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.39 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.35 |  |
| Miami, FL | VARCHAR | 0.0% |                . |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.38 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.35 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.39 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.37 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.37 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.36 |  |
| North Port, FL | VARCHAR | 0.0% |                . |  |
| Ocala, FL | VARCHAR | 0.0% |                . |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.35 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.35 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.37 |  |
| Orlando, FL | VARCHAR | 0.0% |                . |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.37 |  |
| Palm Bay, FL | VARCHAR | 0.0% |                . |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.36 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.38 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.36 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.37 |  |
| Port Chester, NY | VARCHAR | 0.0% |                . |  |
| Portland, OR | VARCHAR | 0.0% | 0.33 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.37 |  |
| Providence, RI | VARCHAR | 0.0% | 0.35 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.37 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.37 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.37 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.35 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.39 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.37 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.36 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.35 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.36 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.35 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.37 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.33 |  |
| Seattle, WA | VARCHAR | 0.0% |                . |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.37 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.36 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.35 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.35 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.35 |  |
| Suffolk County, NY | VARCHAR | 0.0% |                . |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.35 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.37 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.37 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.39 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.35 |  |
| Vancouver, WA | VARCHAR | 0.0% |                . |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.38 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.35 |  |
| Washington, DC | VARCHAR | 0.0% | 0.36 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.37 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.37 |  |
| Worcester, MA | VARCHAR | 0.0% |                . |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.37 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME24-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File_April 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_b_f45e4398b6b0_15

DME24-B / Former CBA National Mail-Order DTS Fee Schedule_April 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.63 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| source_edition | VARCHAR | 0.0% | DME24-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule_April 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_b_f45e4398b6b0_18

DME24-B / Former CBA ZIP Code File_April 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,111

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202402 |  |
| source_edition | VARCHAR | 0.0% | DME24-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File_April 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_b_f45e4398b6b0_5

DME24-B / DMEPEN_APR.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 50

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MOD | VARCHAR | 0.0% |  |  |
| MOD2 | VARCHAR | 0.0% |  |  |
| AL(NR) | VARCHAR | 0.0% | 0.00 |  |
| AL(R) | VARCHAR | 0.0% | 0.00 |  |
| AR(NR) | VARCHAR | 0.0% | 0.00 |  |
| AR(R) | VARCHAR | 0.0% | 0.00 |  |
| AZ(NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ(R) | VARCHAR | 0.0% | 0.00 |  |
| CA(NR) | VARCHAR | 0.0% | 0.00 |  |
| CA(R) | VARCHAR | 0.0% | 0.00 |  |
| CO(NR) | VARCHAR | 0.0% | 0.00 |  |
| CO(R) | VARCHAR | 0.0% | 0.00 |  |
| CT(NR) | VARCHAR | 0.0% | 0.00 |  |
| CT(R) | VARCHAR | 0.0% | 0.00 |  |
| DC(NR) | VARCHAR | 0.0% | 0.00 |  |
| DC(R) | VARCHAR | 0.0% | 0.00 |  |
| DE(NR) | VARCHAR | 0.0% | 0.00 |  |
| DE(R) | VARCHAR | 0.0% | 0.00 |  |
| FL(NR) | VARCHAR | 0.0% | 0.00 |  |
| FL(R) | VARCHAR | 0.0% | 0.00 |  |
| GA(NR) | VARCHAR | 0.0% | 0.00 |  |
| GA(R) | VARCHAR | 0.0% | 0.00 |  |
| IA(NR) | VARCHAR | 0.0% | 0.00 |  |
| IA(R) | VARCHAR | 0.0% | 0.00 |  |
| ID(NR) | VARCHAR | 0.0% | 0.00 |  |
| ID(R) | VARCHAR | 0.0% | 0.00 |  |
| IL(NR) | VARCHAR | 0.0% | 0.00 |  |
| IL(R) | VARCHAR | 0.0% | 0.00 |  |
| IN(NR) | VARCHAR | 0.0% | 0.00 |  |
| IN(R) | VARCHAR | 0.0% | 0.00 |  |
| KS(NR) | VARCHAR | 0.0% | 0.00 |  |
| KS(R) | VARCHAR | 0.0% | 0.00 |  |
| KY(NR) | VARCHAR | 0.0% | 0.00 |  |
| KY(R) | VARCHAR | 0.0% | 0.00 |  |
| LA(NR) | VARCHAR | 0.0% | 0.00 |  |
| LA(R) | VARCHAR | 0.0% | 0.00 |  |
| MA(NR) | VARCHAR | 0.0% | 0.00 |  |
| MA(R) | VARCHAR | 0.0% | 0.00 |  |
| MD(NR) | VARCHAR | 0.0% | 0.00 |  |
| MD(R) | VARCHAR | 0.0% | 0.00 |  |
| ME(NR) | VARCHAR | 0.0% | 0.00 |  |
| ME(R) | VARCHAR | 0.0% | 0.00 |  |
| MI(NR) | VARCHAR | 0.0% | 0.00 |  |
| MI(R) | VARCHAR | 0.0% | 0.00 |  |
| MN(NR) | VARCHAR | 0.0% | 0.00 |  |
| MN(R) | VARCHAR | 0.0% | 0.00 |  |
| MO(NR) | VARCHAR | 0.0% | 0.00 |  |
| MO(R) | VARCHAR | 0.0% | 0.00 |  |
| MS(NR) | VARCHAR | 0.0% | 0.00 |  |
| MS(R) | VARCHAR | 0.0% | 0.00 |  |
| MT(NR) | VARCHAR | 0.0% | 0.00 |  |
| MT(R) | VARCHAR | 0.0% | 0.00 |  |
| NC(NR) | VARCHAR | 0.0% | 0.00 |  |
| NC(R) | VARCHAR | 0.0% | 0.00 |  |
| ND(NR) | VARCHAR | 0.0% | 0.00 |  |
| ND(R) | VARCHAR | 0.0% | 0.00 |  |
| NE(NR) | VARCHAR | 0.0% | 0.00 |  |
| NE(R) | VARCHAR | 0.0% | 0.00 |  |
| NH(NR) | VARCHAR | 0.0% | 0.00 |  |
| NH(R) | VARCHAR | 0.0% | 0.00 |  |
| NJ(NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ(R) | VARCHAR | 0.0% | 0.00 |  |
| NM(NR) | VARCHAR | 0.0% | 0.00 |  |
| NM(R) | VARCHAR | 0.0% | 0.00 |  |
| NV(NR) | VARCHAR | 0.0% | 0.00 |  |
| NV(R) | VARCHAR | 0.0% | 0.00 |  |
| NY(NR) | VARCHAR | 0.0% | 0.00 |  |
| NY(R) | VARCHAR | 0.0% | 0.00 |  |
| OH(NR) | VARCHAR | 0.0% | 0.00 |  |
| OH(R) | VARCHAR | 0.0% | 0.00 |  |
| OK(NR) | VARCHAR | 0.0% | 0.00 |  |
| OK(R) | VARCHAR | 0.0% | 0.00 |  |
| OR(NR) | VARCHAR | 0.0% | 0.00 |  |
| OR(R) | VARCHAR | 0.0% | 0.00 |  |
| PA(NR) | VARCHAR | 0.0% | 0.00 |  |
| PA(R) | VARCHAR | 0.0% | 0.00 |  |
| RI(NR) | VARCHAR | 0.0% | 0.00 |  |
| RI(R) | VARCHAR | 0.0% | 0.00 |  |
| SC(NR) | VARCHAR | 0.0% | 0.00 |  |
| SC(R) | VARCHAR | 0.0% | 0.00 |  |
| SD(NR) | VARCHAR | 0.0% | 0.00 |  |
| SD(R) | VARCHAR | 0.0% | 0.00 |  |
| TN(NR) | VARCHAR | 0.0% | 0.00 |  |
| TN(R) | VARCHAR | 0.0% | 0.00 |  |
| TX(NR) | VARCHAR | 0.0% | 0.00 |  |
| TX(R) | VARCHAR | 0.0% | 0.00 |  |
| UT(NR) | VARCHAR | 0.0% | 0.00 |  |
| UT(R) | VARCHAR | 0.0% | 0.00 |  |
| VA(NR) | VARCHAR | 0.0% | 0.00 |  |
| VA(R) | VARCHAR | 0.0% | 0.00 |  |
| VT(NR) | VARCHAR | 0.0% | 0.00 |  |
| VT(R) | VARCHAR | 0.0% | 0.00 |  |
| WA(NR) | VARCHAR | 0.0% | 0.00 |  |
| WA(R) | VARCHAR | 0.0% | 0.00 |  |
| WI(NR) | VARCHAR | 0.0% | 0.00 |  |
| WI(R) | VARCHAR | 0.0% | 0.00 |  |
| WV(NR) | VARCHAR | 0.0% | 0.00 |  |
| WV(R) | VARCHAR | 0.0% | 0.00 |  |
| WY(NR) | VARCHAR | 0.0% | 0.00 |  |
| WY(R) | VARCHAR | 0.0% | 0.00 |  |
| AK(NR) | VARCHAR | 0.0% | 0.56 |  |
| AK(R) | VARCHAR | 0.0% | 0.00 |  |
| HI(NR) | VARCHAR | 0.0% | 0.56 |  |
| HI(R) | VARCHAR | 0.0% | 0.00 |  |
| PR(NR) | VARCHAR | 0.0% | 0.56 |  |
| PR(R) | VARCHAR | 0.0% | 0.00 |  |
| VI(NR) | VARCHAR | 0.0% | 0.56 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Desc | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME24-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_APR.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_b_f45e4398b6b0_8

DME24-B / DMEPOS_APR.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,459

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME24-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_APR.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_c_7ac3037e756a_1

DME24-C / DME Rural ZIP Code Quarter 3, 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,946

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202403 |  |
| source_edition | VARCHAR | 0.0% | DME24-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural ZIP Code Quarter 3, 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_c_7ac3037e756a_12

DME24-C / Former CBA National Mail-Order DTS Fee Schedule_July 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.63 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| source_edition | VARCHAR | 0.0% | DME24-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule_July 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_c_7ac3037e756a_15

DME24-C / Former CBA ZIP Code File_July 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,111

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202403 |  |
| source_edition | VARCHAR | 0.0% | DME24-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File_July 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_c_7ac3037e756a_5

DME24-C / DMEPOS_Jul.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,459

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME24-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Jul.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_c_7ac3037e756a_9

DME24-C / Former CBA Fee Schedule File_July 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 614

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.37 |  |
| Akron, OH | VARCHAR | 0.0% | 0.37 |  |
| Albany, NY | VARCHAR | 0.0% | 0.35 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.37 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.33 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.37 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.37 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.37 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.37 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.33 |  |
| Austin, TX | VARCHAR | 0.0% | 0.35 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.36 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.38 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.36 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.33 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.38 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.39 |  |
| Boston, MA | VARCHAR | 0.0% |                . |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.38 |  |
| Bristol County, MA | VARCHAR | 0.0% |                . |  |
| Bronx, NY | VARCHAR | 0.0% | 0.37 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.36 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.37 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.37 |  |
| Cape Coral, FL | VARCHAR | 0.0% |                . |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.37 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.37 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.38 |  |
| Chattanooga, TN | VARCHAR | 0.0% |                . |  |
| Chester County, SC | VARCHAR | 0.0% | 0.37 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.40 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.37 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.37 |  |
| Colorado Springs, CO | VARCHAR | 0.0% |                . |  |
| Columbia, SC | VARCHAR | 0.0% | 0.37 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.37 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.36 |  |
| Covington, KY | VARCHAR | 0.0% | 0.37 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.38 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.37 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.37 |  |
| Deltona, FL | VARCHAR | 0.0% |                . |  |
| Denver, CO | VARCHAR | 0.0% |                . |  |
| Detroit, MI | VARCHAR | 0.0% | 0.38 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.33 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.35 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.37 |  |
| Flint, MI | VARCHAR | 0.0% | 0.38 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.36 |  |
| Gary, IN | VARCHAR | 0.0% | 0.39 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.38 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.37 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.37 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.38 |  |
| Honolulu, HI | VARCHAR | 0.0% |                . |  |
| Houston, TX | VARCHAR | 0.0% | 0.35 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.36 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.38 |  |
| Jackson, MS | VARCHAR | 0.0% |                . |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.36 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.39 |  |
| Jersey City, NJ | VARCHAR | 0.0% |                . |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.37 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.37 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.37 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.40 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.36 |  |
| Lakeland, FL | VARCHAR | 0.0% |                . |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.39 |  |
| Little Rock, AR | VARCHAR | 0.0% |                . |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.36 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.36 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.35 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.39 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.35 |  |
| Miami, FL | VARCHAR | 0.0% |                . |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.38 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.35 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.39 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.37 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.37 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.36 |  |
| North Port, FL | VARCHAR | 0.0% |                . |  |
| Ocala, FL | VARCHAR | 0.0% |                . |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.35 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.35 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.37 |  |
| Orlando, FL | VARCHAR | 0.0% |                . |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.37 |  |
| Palm Bay, FL | VARCHAR | 0.0% |                . |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.36 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.38 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.36 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.37 |  |
| Port Chester, NY | VARCHAR | 0.0% |                . |  |
| Portland, OR | VARCHAR | 0.0% | 0.33 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.37 |  |
| Providence, RI | VARCHAR | 0.0% | 0.35 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.37 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.37 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.37 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.35 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.39 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.37 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.36 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.35 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.36 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.35 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.37 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.33 |  |
| Seattle, WA | VARCHAR | 0.0% |                . |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.37 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.36 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.35 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.35 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.35 |  |
| Suffolk County, NY | VARCHAR | 0.0% |                . |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.35 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.37 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.37 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.39 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.35 |  |
| Vancouver, WA | VARCHAR | 0.0% |                . |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.38 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.35 |  |
| Washington, DC | VARCHAR | 0.0% | 0.36 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.37 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.37 |  |
| Worcester, MA | VARCHAR | 0.0% |                . |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.37 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME24-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File_July 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_d_9fb488023d8e_1

DME24-D / DME Rural ZIP Code Quarter 4, 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,932

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202404 |  |
| source_edition | VARCHAR | 0.0% | DME24-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural ZIP Code Quarter 4, 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_d_9fb488023d8e_12

DME24-D / Former CBA National Mail-Order DTS Fee Schedule_OCT 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.63 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| source_edition | VARCHAR | 0.0% | DME24-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule_OCT 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_d_9fb488023d8e_15

DME24-D / Former CBA ZIP Code File_OCT 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,113

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202404 |  |
| source_edition | VARCHAR | 0.0% | DME24-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File_OCT 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_d_9fb488023d8e_5

DME24-D / DMEPOS_OCT.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,474

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME24-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_OCT.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme24_d_9fb488023d8e_9

DME24-D / Former CBA Fee Schedule File_OCT 2024.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 614

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.37 |  |
| Akron, OH | VARCHAR | 0.0% | 0.37 |  |
| Albany, NY | VARCHAR | 0.0% | 0.35 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.37 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.33 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.37 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.37 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.37 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.37 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.33 |  |
| Austin, TX | VARCHAR | 0.0% | 0.35 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.36 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.38 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.36 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.33 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.38 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.39 |  |
| Boston, MA | VARCHAR | 0.0% |                . |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.38 |  |
| Bristol County, MA | VARCHAR | 0.0% |                . |  |
| Bronx, NY | VARCHAR | 0.0% | 0.37 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.36 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.37 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.37 |  |
| Cape Coral, FL | VARCHAR | 0.0% |                . |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.37 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.37 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.38 |  |
| Chattanooga, TN | VARCHAR | 0.0% |                . |  |
| Chester County, SC | VARCHAR | 0.0% | 0.37 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.40 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.37 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.37 |  |
| Colorado Springs, CO | VARCHAR | 0.0% |                . |  |
| Columbia, SC | VARCHAR | 0.0% | 0.37 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.37 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.36 |  |
| Covington, KY | VARCHAR | 0.0% | 0.37 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.38 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.37 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.37 |  |
| Deltona, FL | VARCHAR | 0.0% |                . |  |
| Denver, CO | VARCHAR | 0.0% |                . |  |
| Detroit, MI | VARCHAR | 0.0% | 0.38 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.33 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.35 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.37 |  |
| Flint, MI | VARCHAR | 0.0% | 0.38 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.36 |  |
| Gary, IN | VARCHAR | 0.0% | 0.39 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.38 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.37 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.37 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.38 |  |
| Honolulu, HI | VARCHAR | 0.0% |                . |  |
| Houston, TX | VARCHAR | 0.0% | 0.35 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.36 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.38 |  |
| Jackson, MS | VARCHAR | 0.0% |                . |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.36 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.39 |  |
| Jersey City, NJ | VARCHAR | 0.0% |                . |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.37 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.37 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.37 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.40 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.36 |  |
| Lakeland, FL | VARCHAR | 0.0% |                . |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.39 |  |
| Little Rock, AR | VARCHAR | 0.0% |                . |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.36 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.36 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.35 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.39 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.35 |  |
| Miami, FL | VARCHAR | 0.0% |                . |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.38 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.35 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.39 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.37 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.37 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.36 |  |
| North Port, FL | VARCHAR | 0.0% |                . |  |
| Ocala, FL | VARCHAR | 0.0% |                . |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.35 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.35 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.37 |  |
| Orlando, FL | VARCHAR | 0.0% |                . |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.37 |  |
| Palm Bay, FL | VARCHAR | 0.0% |                . |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.36 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.38 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.36 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.37 |  |
| Port Chester, NY | VARCHAR | 0.0% |                . |  |
| Portland, OR | VARCHAR | 0.0% | 0.33 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.37 |  |
| Providence, RI | VARCHAR | 0.0% | 0.35 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.37 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.37 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.37 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.35 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.39 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.37 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.36 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.35 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.36 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.35 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.37 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.33 |  |
| Seattle, WA | VARCHAR | 0.0% |                . |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.37 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.36 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.35 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.35 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.35 |  |
| Suffolk County, NY | VARCHAR | 0.0% |                . |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.35 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.37 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.37 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.39 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.35 |  |
| Vancouver, WA | VARCHAR | 0.0% |                . |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.38 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.35 |  |
| Washington, DC | VARCHAR | 0.0% | 0.36 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.37 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.37 |  |
| Worcester, MA | VARCHAR | 0.0% |                . |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.37 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME24-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File_OCT 2024.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_a_4f40c0439259_1

DME25-A / DME Rural ZIP Code Quarter 1, 2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,913

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202501 |  |
| source_edition | VARCHAR | 0.0% | DME25-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural ZIP Code Quarter 1, 2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_a_4f40c0439259_12

DME25-A / Former CBA Fee Schedule File_JAN 2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 614

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.38 |  |
| Akron, OH | VARCHAR | 0.0% | 0.38 |  |
| Albany, NY | VARCHAR | 0.0% | 0.36 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.38 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.34 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.38 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.38 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.38 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.38 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.34 |  |
| Austin, TX | VARCHAR | 0.0% | 0.36 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.37 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.39 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.37 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.34 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.39 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.40 |  |
| Boston, MA | VARCHAR | 0.0% |                . |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.39 |  |
| Bristol County, MA | VARCHAR | 0.0% |                . |  |
| Bronx, NY | VARCHAR | 0.0% | 0.38 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.37 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.38 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.38 |  |
| Cape Coral, FL | VARCHAR | 0.0% |                . |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.38 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.38 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.39 |  |
| Chattanooga, TN | VARCHAR | 0.0% |                . |  |
| Chester County, SC | VARCHAR | 0.0% | 0.38 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.41 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.38 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.38 |  |
| Colorado Springs, CO | VARCHAR | 0.0% |                . |  |
| Columbia, SC | VARCHAR | 0.0% | 0.38 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.38 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.37 |  |
| Covington, KY | VARCHAR | 0.0% | 0.38 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.39 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.38 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.38 |  |
| Deltona, FL | VARCHAR | 0.0% |                . |  |
| Denver, CO | VARCHAR | 0.0% |                . |  |
| Detroit, MI | VARCHAR | 0.0% | 0.39 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.34 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.36 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.38 |  |
| Flint, MI | VARCHAR | 0.0% | 0.39 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.37 |  |
| Gary, IN | VARCHAR | 0.0% | 0.40 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.39 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.38 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.38 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.39 |  |
| Honolulu, HI | VARCHAR | 0.0% |                . |  |
| Houston, TX | VARCHAR | 0.0% | 0.36 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.37 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.39 |  |
| Jackson, MS | VARCHAR | 0.0% |                . |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.37 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.40 |  |
| Jersey City, NJ | VARCHAR | 0.0% |                . |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.38 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.38 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.38 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.41 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.37 |  |
| Lakeland, FL | VARCHAR | 0.0% |                . |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.40 |  |
| Little Rock, AR | VARCHAR | 0.0% |                . |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.37 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.37 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.36 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.40 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.36 |  |
| Miami, FL | VARCHAR | 0.0% |                . |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.39 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.36 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.40 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.38 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.38 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.37 |  |
| North Port, FL | VARCHAR | 0.0% |                . |  |
| Ocala, FL | VARCHAR | 0.0% |                . |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.36 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.36 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.38 |  |
| Orlando, FL | VARCHAR | 0.0% |                . |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.38 |  |
| Palm Bay, FL | VARCHAR | 0.0% |                . |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.37 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.39 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.37 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.38 |  |
| Port Chester, NY | VARCHAR | 0.0% |                . |  |
| Portland, OR | VARCHAR | 0.0% | 0.34 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.38 |  |
| Providence, RI | VARCHAR | 0.0% | 0.36 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.38 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.38 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.38 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.36 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.40 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.38 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.37 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.36 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.37 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.36 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.38 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.34 |  |
| Seattle, WA | VARCHAR | 0.0% |                . |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.38 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.37 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.36 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.36 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.36 |  |
| Suffolk County, NY | VARCHAR | 0.0% |                . |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.36 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.38 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.38 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.40 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.36 |  |
| Vancouver, WA | VARCHAR | 0.0% |                . |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.39 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.36 |  |
| Washington, DC | VARCHAR | 0.0% | 0.37 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.38 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.38 |  |
| Worcester, MA | VARCHAR | 0.0% |                . |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.38 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME25-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File_JAN 2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_a_4f40c0439259_15

DME25-A / Former CBA National Mail-Order DTS Fee Schedule - JAN 2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.65 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| source_edition | VARCHAR | 0.0% | DME25-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule - JAN 2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_a_4f40c0439259_18

DME25-A / Former CBA ZIP Code File - JAN 2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,119

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202501 |  |
| source_edition | VARCHAR | 0.0% | DME25-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File - JAN 2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_a_4f40c0439259_5

DME25-A / DMEPEN_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 50

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MOD | VARCHAR | 0.0% |  |  |
| MOD2 | VARCHAR | 0.0% |  |  |
| AL(NR) | VARCHAR | 0.0% | 0.00 |  |
| AL(R) | VARCHAR | 0.0% | 0.00 |  |
| AR(NR) | VARCHAR | 0.0% | 0.00 |  |
| AR(R) | VARCHAR | 0.0% | 0.00 |  |
| AZ(NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ(R) | VARCHAR | 0.0% | 0.00 |  |
| CA(NR) | VARCHAR | 0.0% | 0.00 |  |
| CA(R) | VARCHAR | 0.0% | 0.00 |  |
| CO(NR) | VARCHAR | 0.0% | 0.00 |  |
| CO(R) | VARCHAR | 0.0% | 0.00 |  |
| CT(NR) | VARCHAR | 0.0% | 0.00 |  |
| CT(R) | VARCHAR | 0.0% | 0.00 |  |
| DC(NR) | VARCHAR | 0.0% | 0.00 |  |
| DC(R) | VARCHAR | 0.0% | 0.00 |  |
| DE(NR) | VARCHAR | 0.0% | 0.00 |  |
| DE(R) | VARCHAR | 0.0% | 0.00 |  |
| FL(NR) | VARCHAR | 0.0% | 0.00 |  |
| FL(R) | VARCHAR | 0.0% | 0.00 |  |
| GA(NR) | VARCHAR | 0.0% | 0.00 |  |
| GA(R) | VARCHAR | 0.0% | 0.00 |  |
| IA(NR) | VARCHAR | 0.0% | 0.00 |  |
| IA(R) | VARCHAR | 0.0% | 0.00 |  |
| ID(NR) | VARCHAR | 0.0% | 0.00 |  |
| ID(R) | VARCHAR | 0.0% | 0.00 |  |
| IL(NR) | VARCHAR | 0.0% | 0.00 |  |
| IL(R) | VARCHAR | 0.0% | 0.00 |  |
| IN(NR) | VARCHAR | 0.0% | 0.00 |  |
| IN(R) | VARCHAR | 0.0% | 0.00 |  |
| KS(NR) | VARCHAR | 0.0% | 0.00 |  |
| KS(R) | VARCHAR | 0.0% | 0.00 |  |
| KY(NR) | VARCHAR | 0.0% | 0.00 |  |
| KY(R) | VARCHAR | 0.0% | 0.00 |  |
| LA(NR) | VARCHAR | 0.0% | 0.00 |  |
| LA(R) | VARCHAR | 0.0% | 0.00 |  |
| MA(NR) | VARCHAR | 0.0% | 0.00 |  |
| MA(R) | VARCHAR | 0.0% | 0.00 |  |
| MD(NR) | VARCHAR | 0.0% | 0.00 |  |
| MD(R) | VARCHAR | 0.0% | 0.00 |  |
| ME(NR) | VARCHAR | 0.0% | 0.00 |  |
| ME(R) | VARCHAR | 0.0% | 0.00 |  |
| MI(NR) | VARCHAR | 0.0% | 0.00 |  |
| MI(R) | VARCHAR | 0.0% | 0.00 |  |
| MN(NR) | VARCHAR | 0.0% | 0.00 |  |
| MN(R) | VARCHAR | 0.0% | 0.00 |  |
| MO(NR) | VARCHAR | 0.0% | 0.00 |  |
| MO(R) | VARCHAR | 0.0% | 0.00 |  |
| MS(NR) | VARCHAR | 0.0% | 0.00 |  |
| MS(R) | VARCHAR | 0.0% | 0.00 |  |
| MT(NR) | VARCHAR | 0.0% | 0.00 |  |
| MT(R) | VARCHAR | 0.0% | 0.00 |  |
| NC(NR) | VARCHAR | 0.0% | 0.00 |  |
| NC(R) | VARCHAR | 0.0% | 0.00 |  |
| ND(NR) | VARCHAR | 0.0% | 0.00 |  |
| ND(R) | VARCHAR | 0.0% | 0.00 |  |
| NE(NR) | VARCHAR | 0.0% | 0.00 |  |
| NE(R) | VARCHAR | 0.0% | 0.00 |  |
| NH(NR) | VARCHAR | 0.0% | 0.00 |  |
| NH(R) | VARCHAR | 0.0% | 0.00 |  |
| NJ(NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ(R) | VARCHAR | 0.0% | 0.00 |  |
| NM(NR) | VARCHAR | 0.0% | 0.00 |  |
| NM(R) | VARCHAR | 0.0% | 0.00 |  |
| NV(NR) | VARCHAR | 0.0% | 0.00 |  |
| NV(R) | VARCHAR | 0.0% | 0.00 |  |
| NY(NR) | VARCHAR | 0.0% | 0.00 |  |
| NY(R) | VARCHAR | 0.0% | 0.00 |  |
| OH(NR) | VARCHAR | 0.0% | 0.00 |  |
| OH(R) | VARCHAR | 0.0% | 0.00 |  |
| OK(NR) | VARCHAR | 0.0% | 0.00 |  |
| OK(R) | VARCHAR | 0.0% | 0.00 |  |
| OR(NR) | VARCHAR | 0.0% | 0.00 |  |
| OR(R) | VARCHAR | 0.0% | 0.00 |  |
| PA(NR) | VARCHAR | 0.0% | 0.00 |  |
| PA(R) | VARCHAR | 0.0% | 0.00 |  |
| RI(NR) | VARCHAR | 0.0% | 0.00 |  |
| RI(R) | VARCHAR | 0.0% | 0.00 |  |
| SC(NR) | VARCHAR | 0.0% | 0.00 |  |
| SC(R) | VARCHAR | 0.0% | 0.00 |  |
| SD(NR) | VARCHAR | 0.0% | 0.00 |  |
| SD(R) | VARCHAR | 0.0% | 0.00 |  |
| TN(NR) | VARCHAR | 0.0% | 0.00 |  |
| TN(R) | VARCHAR | 0.0% | 0.00 |  |
| TX(NR) | VARCHAR | 0.0% | 0.00 |  |
| TX(R) | VARCHAR | 0.0% | 0.00 |  |
| UT(NR) | VARCHAR | 0.0% | 0.00 |  |
| UT(R) | VARCHAR | 0.0% | 0.00 |  |
| VA(NR) | VARCHAR | 0.0% | 0.00 |  |
| VA(R) | VARCHAR | 0.0% | 0.00 |  |
| VT(NR) | VARCHAR | 0.0% | 0.00 |  |
| VT(R) | VARCHAR | 0.0% | 0.00 |  |
| WA(NR) | VARCHAR | 0.0% | 0.00 |  |
| WA(R) | VARCHAR | 0.0% | 0.00 |  |
| WI(NR) | VARCHAR | 0.0% | 0.00 |  |
| WI(R) | VARCHAR | 0.0% | 0.00 |  |
| WV(NR) | VARCHAR | 0.0% | 0.00 |  |
| WV(R) | VARCHAR | 0.0% | 0.00 |  |
| WY(NR) | VARCHAR | 0.0% | 0.00 |  |
| WY(R) | VARCHAR | 0.0% | 0.00 |  |
| AK(NR) | VARCHAR | 0.0% | 0.58 |  |
| AK(R) | VARCHAR | 0.0% | 0.00 |  |
| HI(NR) | VARCHAR | 0.0% | 0.58 |  |
| HI(R) | VARCHAR | 0.0% | 0.00 |  |
| PR(NR) | VARCHAR | 0.0% | 0.58 |  |
| PR(R) | VARCHAR | 0.0% | 0.00 |  |
| VI(NR) | VARCHAR | 0.0% | 0.58 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Desc | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME25-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_a_4f40c0439259_8

DME25-A / DMEPOS_JAN.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,487

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME25-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JAN.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_b_9716ff33d7b4_1

DME25-B / DME Rural ZIP Code Quarter 2, 2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,912

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202502 |  |
| source_edition | VARCHAR | 0.0% | DME25-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural ZIP Code Quarter 2, 2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_b_9716ff33d7b4_12

DME25-B / Former CBA National Mail-Order DTS Fee Schedule- APR2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.65 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| source_edition | VARCHAR | 0.0% | DME25-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule- APR2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_b_9716ff33d7b4_15

DME25-B / Former CBA ZIP Code File- APR2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,124

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202502 |  |
| source_edition | VARCHAR | 0.0% | DME25-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File- APR2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_b_9716ff33d7b4_5

DME25-B / DMEPOS25_APR.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,511

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME25-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS25_APR.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_b_9716ff33d7b4_9

DME25-B / Former CBA Fee Schedule File- APR2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 617

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.38 |  |
| Akron, OH | VARCHAR | 0.0% | 0.38 |  |
| Albany, NY | VARCHAR | 0.0% | 0.36 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.38 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.34 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.38 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.38 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.38 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.38 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.34 |  |
| Austin, TX | VARCHAR | 0.0% | 0.36 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.37 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.39 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.37 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.34 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.39 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.40 |  |
| Boston, MA | VARCHAR | 0.0% |                . |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.39 |  |
| Bristol County, MA | VARCHAR | 0.0% |                . |  |
| Bronx, NY | VARCHAR | 0.0% | 0.38 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.37 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.38 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.38 |  |
| Cape Coral, FL | VARCHAR | 0.0% |                . |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.38 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.38 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.39 |  |
| Chattanooga, TN | VARCHAR | 0.0% |                . |  |
| Chester County, SC | VARCHAR | 0.0% | 0.38 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.41 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.38 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.38 |  |
| Colorado Springs, CO | VARCHAR | 0.0% |                . |  |
| Columbia, SC | VARCHAR | 0.0% | 0.38 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.38 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.37 |  |
| Covington, KY | VARCHAR | 0.0% | 0.38 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.39 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.38 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.38 |  |
| Deltona, FL | VARCHAR | 0.0% |                . |  |
| Denver, CO | VARCHAR | 0.0% |                . |  |
| Detroit, MI | VARCHAR | 0.0% | 0.39 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.34 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.36 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.38 |  |
| Flint, MI | VARCHAR | 0.0% | 0.39 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.37 |  |
| Gary, IN | VARCHAR | 0.0% | 0.40 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.39 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.38 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.38 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.39 |  |
| Honolulu, HI | VARCHAR | 0.0% |                . |  |
| Houston, TX | VARCHAR | 0.0% | 0.36 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.37 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.39 |  |
| Jackson, MS | VARCHAR | 0.0% |                . |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.37 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.40 |  |
| Jersey City, NJ | VARCHAR | 0.0% |                . |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.38 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.38 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.38 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.41 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.37 |  |
| Lakeland, FL | VARCHAR | 0.0% |                . |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.40 |  |
| Little Rock, AR | VARCHAR | 0.0% |                . |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.37 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.37 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.36 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.40 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.36 |  |
| Miami, FL | VARCHAR | 0.0% |                . |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.39 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.36 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.40 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.38 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.38 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.37 |  |
| North Port, FL | VARCHAR | 0.0% |                . |  |
| Ocala, FL | VARCHAR | 0.0% |                . |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.36 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.36 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.38 |  |
| Orlando, FL | VARCHAR | 0.0% |                . |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.38 |  |
| Palm Bay, FL | VARCHAR | 0.0% |                . |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.37 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.39 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.37 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.38 |  |
| Port Chester, NY | VARCHAR | 0.0% |                . |  |
| Portland, OR | VARCHAR | 0.0% | 0.34 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.38 |  |
| Providence, RI | VARCHAR | 0.0% | 0.36 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.38 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.38 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.38 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.36 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.40 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.38 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.37 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.36 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.37 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.36 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.38 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.34 |  |
| Seattle, WA | VARCHAR | 0.0% |                . |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.38 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.37 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.36 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.36 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.36 |  |
| Suffolk County, NY | VARCHAR | 0.0% |                . |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.36 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.38 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.38 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.40 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.36 |  |
| Vancouver, WA | VARCHAR | 0.0% |                . |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.39 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.36 |  |
| Washington, DC | VARCHAR | 0.0% | 0.37 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.38 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.38 |  |
| Worcester, MA | VARCHAR | 0.0% |                . |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.38 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME25-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File- APR2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_c_b7537e8ae7b2_10

DME25-C / Former CBA National Mail-Order DTS Fee Schedule- JUL2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.65 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| source_edition | VARCHAR | 0.0% | DME25-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule- JUL2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_c_b7537e8ae7b2_13

DME25-C / Former CBA Fee Schedule File- July2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 617

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.38 |  |
| Akron, OH | VARCHAR | 0.0% | 0.38 |  |
| Albany, NY | VARCHAR | 0.0% | 0.36 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.38 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.34 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.38 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.38 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.38 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.38 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.34 |  |
| Austin, TX | VARCHAR | 0.0% | 0.36 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.37 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.39 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.37 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.34 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.39 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.40 |  |
| Boston, MA | VARCHAR | 0.0% |                . |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.39 |  |
| Bristol County, MA | VARCHAR | 0.0% |                . |  |
| Bronx, NY | VARCHAR | 0.0% | 0.38 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.37 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.38 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.38 |  |
| Cape Coral, FL | VARCHAR | 0.0% |                . |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.38 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.38 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.39 |  |
| Chattanooga, TN | VARCHAR | 0.0% |                . |  |
| Chester County, SC | VARCHAR | 0.0% | 0.38 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.41 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.38 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.38 |  |
| Colorado Springs, CO | VARCHAR | 0.0% |                . |  |
| Columbia, SC | VARCHAR | 0.0% | 0.38 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.38 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.37 |  |
| Covington, KY | VARCHAR | 0.0% | 0.38 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.39 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.38 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.38 |  |
| Deltona, FL | VARCHAR | 0.0% |                . |  |
| Denver, CO | VARCHAR | 0.0% |                . |  |
| Detroit, MI | VARCHAR | 0.0% | 0.39 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.34 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.36 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.38 |  |
| Flint, MI | VARCHAR | 0.0% | 0.39 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.37 |  |
| Gary, IN | VARCHAR | 0.0% | 0.40 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.39 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.38 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.38 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.39 |  |
| Honolulu, HI | VARCHAR | 0.0% |                . |  |
| Houston, TX | VARCHAR | 0.0% | 0.36 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.37 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.39 |  |
| Jackson, MS | VARCHAR | 0.0% |                . |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.37 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.40 |  |
| Jersey City, NJ | VARCHAR | 0.0% |                . |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.38 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.38 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.38 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.41 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.37 |  |
| Lakeland, FL | VARCHAR | 0.0% |                . |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.40 |  |
| Little Rock, AR | VARCHAR | 0.0% |                . |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.37 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.37 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.36 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.40 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.36 |  |
| Miami, FL | VARCHAR | 0.0% |                . |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.39 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.36 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.40 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.38 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.38 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.37 |  |
| North Port, FL | VARCHAR | 0.0% |                . |  |
| Ocala, FL | VARCHAR | 0.0% |                . |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.36 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.36 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.38 |  |
| Orlando, FL | VARCHAR | 0.0% |                . |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.38 |  |
| Palm Bay, FL | VARCHAR | 0.0% |                . |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.37 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.39 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.37 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.38 |  |
| Port Chester, NY | VARCHAR | 0.0% |                . |  |
| Portland, OR | VARCHAR | 0.0% | 0.34 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.38 |  |
| Providence, RI | VARCHAR | 0.0% | 0.36 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.38 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.38 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.38 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.36 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.40 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.38 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.37 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.36 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.37 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.36 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.38 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.34 |  |
| Seattle, WA | VARCHAR | 0.0% |                . |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.38 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.37 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.36 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.36 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.36 |  |
| Suffolk County, NY | VARCHAR | 0.0% |                . |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.36 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.38 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.38 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.40 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.36 |  |
| Vancouver, WA | VARCHAR | 0.0% |                . |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.39 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.36 |  |
| Washington, DC | VARCHAR | 0.0% | 0.37 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.38 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.38 |  |
| Worcester, MA | VARCHAR | 0.0% |                . |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.38 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME25-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File- July2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_c_b7537e8ae7b2_17

DME25-C / DMEPOS25_JUL.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,511

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME25-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS25_JUL.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_c_b7537e8ae7b2_20

DME25-C / DMEPEN25_JUL.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 50

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| MOD | VARCHAR | 0.0% |  |  |
| MOD2 | VARCHAR | 0.0% |  |  |
| AL(NR) | VARCHAR | 0.0% | 0.00 |  |
| AL(R) | VARCHAR | 0.0% | 0.00 |  |
| AR(NR) | VARCHAR | 0.0% | 0.00 |  |
| AR(R) | VARCHAR | 0.0% | 0.00 |  |
| AZ(NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ(R) | VARCHAR | 0.0% | 0.00 |  |
| CA(NR) | VARCHAR | 0.0% | 0.00 |  |
| CA(R) | VARCHAR | 0.0% | 0.00 |  |
| CO(NR) | VARCHAR | 0.0% | 0.00 |  |
| CO(R) | VARCHAR | 0.0% | 0.00 |  |
| CT(NR) | VARCHAR | 0.0% | 0.00 |  |
| CT(R) | VARCHAR | 0.0% | 0.00 |  |
| DC(NR) | VARCHAR | 0.0% | 0.00 |  |
| DC(R) | VARCHAR | 0.0% | 0.00 |  |
| DE(NR) | VARCHAR | 0.0% | 0.00 |  |
| DE(R) | VARCHAR | 0.0% | 0.00 |  |
| FL(NR) | VARCHAR | 0.0% | 0.00 |  |
| FL(R) | VARCHAR | 0.0% | 0.00 |  |
| GA(NR) | VARCHAR | 0.0% | 0.00 |  |
| GA(R) | VARCHAR | 0.0% | 0.00 |  |
| IA(NR) | VARCHAR | 0.0% | 0.00 |  |
| IA(R) | VARCHAR | 0.0% | 0.00 |  |
| ID(NR) | VARCHAR | 0.0% | 0.00 |  |
| ID(R) | VARCHAR | 0.0% | 0.00 |  |
| IL(NR) | VARCHAR | 0.0% | 0.00 |  |
| IL(R) | VARCHAR | 0.0% | 0.00 |  |
| IN(NR) | VARCHAR | 0.0% | 0.00 |  |
| IN(R) | VARCHAR | 0.0% | 0.00 |  |
| KS(NR) | VARCHAR | 0.0% | 0.00 |  |
| KS(R) | VARCHAR | 0.0% | 0.00 |  |
| KY(NR) | VARCHAR | 0.0% | 0.00 |  |
| KY(R) | VARCHAR | 0.0% | 0.00 |  |
| LA(NR) | VARCHAR | 0.0% | 0.00 |  |
| LA(R) | VARCHAR | 0.0% | 0.00 |  |
| MA(NR) | VARCHAR | 0.0% | 0.00 |  |
| MA(R) | VARCHAR | 0.0% | 0.00 |  |
| MD(NR) | VARCHAR | 0.0% | 0.00 |  |
| MD(R) | VARCHAR | 0.0% | 0.00 |  |
| ME(NR) | VARCHAR | 0.0% | 0.00 |  |
| ME(R) | VARCHAR | 0.0% | 0.00 |  |
| MI(NR) | VARCHAR | 0.0% | 0.00 |  |
| MI(R) | VARCHAR | 0.0% | 0.00 |  |
| MN(NR) | VARCHAR | 0.0% | 0.00 |  |
| MN(R) | VARCHAR | 0.0% | 0.00 |  |
| MO(NR) | VARCHAR | 0.0% | 0.00 |  |
| MO(R) | VARCHAR | 0.0% | 0.00 |  |
| MS(NR) | VARCHAR | 0.0% | 0.00 |  |
| MS(R) | VARCHAR | 0.0% | 0.00 |  |
| MT(NR) | VARCHAR | 0.0% | 0.00 |  |
| MT(R) | VARCHAR | 0.0% | 0.00 |  |
| NC(NR) | VARCHAR | 0.0% | 0.00 |  |
| NC(R) | VARCHAR | 0.0% | 0.00 |  |
| ND(NR) | VARCHAR | 0.0% | 0.00 |  |
| ND(R) | VARCHAR | 0.0% | 0.00 |  |
| NE(NR) | VARCHAR | 0.0% | 0.00 |  |
| NE(R) | VARCHAR | 0.0% | 0.00 |  |
| NH(NR) | VARCHAR | 0.0% | 0.00 |  |
| NH(R) | VARCHAR | 0.0% | 0.00 |  |
| NJ(NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ(R) | VARCHAR | 0.0% | 0.00 |  |
| NM(NR) | VARCHAR | 0.0% | 0.00 |  |
| NM(R) | VARCHAR | 0.0% | 0.00 |  |
| NV(NR) | VARCHAR | 0.0% | 0.00 |  |
| NV(R) | VARCHAR | 0.0% | 0.00 |  |
| NY(NR) | VARCHAR | 0.0% | 0.00 |  |
| NY(R) | VARCHAR | 0.0% | 0.00 |  |
| OH(NR) | VARCHAR | 0.0% | 0.00 |  |
| OH(R) | VARCHAR | 0.0% | 0.00 |  |
| OK(NR) | VARCHAR | 0.0% | 0.00 |  |
| OK(R) | VARCHAR | 0.0% | 0.00 |  |
| OR(NR) | VARCHAR | 0.0% | 0.00 |  |
| OR(R) | VARCHAR | 0.0% | 0.00 |  |
| PA(NR) | VARCHAR | 0.0% | 0.00 |  |
| PA(R) | VARCHAR | 0.0% | 0.00 |  |
| RI(NR) | VARCHAR | 0.0% | 0.00 |  |
| RI(R) | VARCHAR | 0.0% | 0.00 |  |
| SC(NR) | VARCHAR | 0.0% | 0.00 |  |
| SC(R) | VARCHAR | 0.0% | 0.00 |  |
| SD(NR) | VARCHAR | 0.0% | 0.00 |  |
| SD(R) | VARCHAR | 0.0% | 0.00 |  |
| TN(NR) | VARCHAR | 0.0% | 0.00 |  |
| TN(R) | VARCHAR | 0.0% | 0.00 |  |
| TX(NR) | VARCHAR | 0.0% | 0.00 |  |
| TX(R) | VARCHAR | 0.0% | 0.00 |  |
| UT(NR) | VARCHAR | 0.0% | 0.00 |  |
| UT(R) | VARCHAR | 0.0% | 0.00 |  |
| VA(NR) | VARCHAR | 0.0% | 0.00 |  |
| VA(R) | VARCHAR | 0.0% | 0.00 |  |
| VT(NR) | VARCHAR | 0.0% | 0.00 |  |
| VT(R) | VARCHAR | 0.0% | 0.00 |  |
| WA(NR) | VARCHAR | 0.0% | 0.00 |  |
| WA(R) | VARCHAR | 0.0% | 0.00 |  |
| WI(NR) | VARCHAR | 0.0% | 0.00 |  |
| WI(R) | VARCHAR | 0.0% | 0.00 |  |
| WV(NR) | VARCHAR | 0.0% | 0.00 |  |
| WV(R) | VARCHAR | 0.0% | 0.00 |  |
| WY(NR) | VARCHAR | 0.0% | 0.00 |  |
| WY(R) | VARCHAR | 0.0% | 0.00 |  |
| AK(NR) | VARCHAR | 0.0% | 0.58 |  |
| AK(R) | VARCHAR | 0.0% | 0.00 |  |
| HI(NR) | VARCHAR | 0.0% | 0.58 |  |
| HI(R) | VARCHAR | 0.0% | 0.00 |  |
| PR(NR) | VARCHAR | 0.0% | 0.58 |  |
| PR(R) | VARCHAR | 0.0% | 0.00 |  |
| VI(NR) | VARCHAR | 0.0% | 0.58 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Desc | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME25-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN25_JUL.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_c_b7537e8ae7b2_4

DME25-C / DME Rural ZIP Code Quarter 3 2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,910

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202503 |  |
| source_edition | VARCHAR | 0.0% | DME25-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural ZIP Code Quarter 3 2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_c_b7537e8ae7b2_7

DME25-C / Former CBA ZIP Code File- JUL2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,124

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202503 |  |
| source_edition | VARCHAR | 0.0% | DME25-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File- JUL2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_d_1c225243ba73_14

DME25-D / DMEPOS25_Oct.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,512

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME25-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS25_Oct.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_d_1c225243ba73_17

DME25-D / DME Rural ZIP Code Quarter 4, 2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 15,910

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 202504 |  |
| source_edition | VARCHAR | 0.0% | DME25-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME Rural ZIP Code Quarter 4, 2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_d_1c225243ba73_3

DME25-D / Former CBA Fee Schedule File- OCT2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 617

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4557 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% |  |  |
| Aiken County, SC | VARCHAR | 0.0% | 0.38 |  |
| Akron, OH | VARCHAR | 0.0% | 0.38 |  |
| Albany, NY | VARCHAR | 0.0% | 0.36 |  |
| Albuquerque, NM | VARCHAR | 0.0% | 0.38 |  |
| Allentown, PA | VARCHAR | 0.0% | 0.34 |  |
| Arlington, VA | VARCHAR | 0.0% | 0.38 |  |
| Asheville, NC | VARCHAR | 0.0% | 0.38 |  |
| Atlanta, GA | VARCHAR | 0.0% | 0.38 |  |
| Augusta County, GA | VARCHAR | 0.0% | 0.38 |  |
| Aurora, IL | VARCHAR | 0.0% | 0.34 |  |
| Austin, TX | VARCHAR | 0.0% | 0.36 |  |
| Bakersfield, CA | VARCHAR | 0.0% | 0.37 |  |
| Baltimore, MD | VARCHAR | 0.0% | 0.39 |  |
| Baton Rouge, LA | VARCHAR | 0.0% | 0.37 |  |
| Beaumont, TX | VARCHAR | 0.0% | 0.34 |  |
| Birmingham, AL | VARCHAR | 0.0% | 0.39 |  |
| Boise City, ID | VARCHAR | 0.0% | 0.40 |  |
| Boston, MA | VARCHAR | 0.0% |                . |  |
| Bridgeport, CT | VARCHAR | 0.0% | 0.39 |  |
| Bristol County, MA | VARCHAR | 0.0% |                . |  |
| Bronx, NY | VARCHAR | 0.0% | 0.38 |  |
| Buffalo, NY | VARCHAR | 0.0% | 0.37 |  |
| Calvert County, MD | VARCHAR | 0.0% | 0.38 |  |
| Camden, NJ | VARCHAR | 0.0% | 0.38 |  |
| Cape Coral, FL | VARCHAR | 0.0% |                . |  |
| Catoosa County, GA | VARCHAR | 0.0% | 0.38 |  |
| Charleston, SC | VARCHAR | 0.0% | 0.38 |  |
| Charlotte, NC | VARCHAR | 0.0% | 0.39 |  |
| Chattanooga, TN | VARCHAR | 0.0% |                . |  |
| Chester County, SC | VARCHAR | 0.0% | 0.38 |  |
| Chicago, IL | VARCHAR | 0.0% | 0.41 |  |
| Cincinnati, OH | VARCHAR | 0.0% | 0.38 |  |
| Cleveland, OH | VARCHAR | 0.0% | 0.38 |  |
| Colorado Springs, CO | VARCHAR | 0.0% |                . |  |
| Columbia, SC | VARCHAR | 0.0% | 0.38 |  |
| Columbus, OH | VARCHAR | 0.0% | 0.38 |  |
| Council Bluffs, IA | VARCHAR | 0.0% | 0.37 |  |
| Covington, KY | VARCHAR | 0.0% | 0.38 |  |
| Dallas, TX | VARCHAR | 0.0% | 0.39 |  |
| Dayton, OH | VARCHAR | 0.0% | 0.38 |  |
| Dearborn County, IN | VARCHAR | 0.0% | 0.38 |  |
| Deltona, FL | VARCHAR | 0.0% |                . |  |
| Denver, CO | VARCHAR | 0.0% |                . |  |
| Detroit, MI | VARCHAR | 0.0% | 0.39 |  |
| East St. Louis, IL | VARCHAR | 0.0% | 0.34 |  |
| El Paso, TX | VARCHAR | 0.0% | 0.36 |  |
| Elizabeth, NJ | VARCHAR | 0.0% | 0.38 |  |
| Flint, MI | VARCHAR | 0.0% | 0.39 |  |
| Fresno, CA | VARCHAR | 0.0% | 0.37 |  |
| Gary, IN | VARCHAR | 0.0% | 0.40 |  |
| Grand Rapids, MI | VARCHAR | 0.0% | 0.39 |  |
| Greensboro, NC | VARCHAR | 0.0% | 0.38 |  |
| Greenville, SC | VARCHAR | 0.0% | 0.38 |  |
| Hartford, CT | VARCHAR | 0.0% | 0.39 |  |
| Honolulu, HI | VARCHAR | 0.0% |                . |  |
| Houston, TX | VARCHAR | 0.0% | 0.36 |  |
| Huntington, WV | VARCHAR | 0.0% | 0.37 |  |
| Indianapolis, IN | VARCHAR | 0.0% | 0.39 |  |
| Jackson, MS | VARCHAR | 0.0% |                . |  |
| Jacksonville, FL | VARCHAR | 0.0% | 0.37 |  |
| Jeffersonville, IN | VARCHAR | 0.0% | 0.40 |  |
| Jersey City, NJ | VARCHAR | 0.0% |                . |  |
| Kansas City, KS | VARCHAR | 0.0% | 0.38 |  |
| Kansas City, MO | VARCHAR | 0.0% | 0.38 |  |
| Kenosha County, WI | VARCHAR | 0.0% | 0.38 |  |
| Knoxville, TN | VARCHAR | 0.0% | 0.41 |  |
| Lake County, IL | VARCHAR | 0.0% | 0.37 |  |
| Lakeland, FL | VARCHAR | 0.0% |                . |  |
| Las Vegas, NV | VARCHAR | 0.0% | 0.40 |  |
| Little Rock, AR | VARCHAR | 0.0% |                . |  |
| Los Angeles County, CA | VARCHAR | 0.0% | 0.37 |  |
| Louisville County, KY | VARCHAR | 0.0% | 0.37 |  |
| McAllen, TX | VARCHAR | 0.0% | 0.36 |  |
| Memphis, TN | VARCHAR | 0.0% | 0.40 |  |
| Mercer County, PA | VARCHAR | 0.0% | 0.36 |  |
| Miami, FL | VARCHAR | 0.0% |                . |  |
| Milwaukee, WI | VARCHAR | 0.0% | 0.39 |  |
| Minneapolis, MN | VARCHAR | 0.0% | 0.36 |  |
| Nashville, TN | VARCHAR | 0.0% | 0.40 |  |
| Nassau County, NY | VARCHAR | 0.0% | 0.38 |  |
| New Haven, CT | VARCHAR | 0.0% | 0.38 |  |
| New Orleans, LA | VARCHAR | 0.0% | 0.37 |  |
| North Port, FL | VARCHAR | 0.0% |                . |  |
| Ocala, FL | VARCHAR | 0.0% |                . |  |
| Oklahoma City, OK | VARCHAR | 0.0% | 0.36 |  |
| Omaha, NE | VARCHAR | 0.0% | 0.36 |  |
| Orange County, CA | VARCHAR | 0.0% | 0.38 |  |
| Orlando, FL | VARCHAR | 0.0% |                . |  |
| Oxnard, CA | VARCHAR | 0.0% | 0.38 |  |
| Palm Bay, FL | VARCHAR | 0.0% |                . |  |
| Philadelphia, PA | VARCHAR | 0.0% | 0.37 |  |
| Phoenix, AZ | VARCHAR | 0.0% | 0.39 |  |
| Pierce County, WI | VARCHAR | 0.0% | 0.37 |  |
| Pittsburgh, PA | VARCHAR | 0.0% | 0.38 |  |
| Port Chester, NY | VARCHAR | 0.0% |                . |  |
| Portland, OR | VARCHAR | 0.0% | 0.34 |  |
| Poughkeepsie, NY | VARCHAR | 0.0% | 0.38 |  |
| Providence, RI | VARCHAR | 0.0% | 0.36 |  |
| Raleigh, NC | VARCHAR | 0.0% | 0.38 |  |
| Richmond, VA | VARCHAR | 0.0% | 0.38 |  |
| Riverside, CA | VARCHAR | 0.0% | 0.38 |  |
| Rochester, NY | VARCHAR | 0.0% | 0.36 |  |
| Rockingham County, NH | VARCHAR | 0.0% | 0.40 |  |
| Sacramento, CA | VARCHAR | 0.0% | 0.38 |  |
| Salt Lake City, UT | VARCHAR | 0.0% | 0.37 |  |
| San Antonio, TX | VARCHAR | 0.0% | 0.36 |  |
| San Diego, CA | VARCHAR | 0.0% | 0.37 |  |
| San Francisco, CA | VARCHAR | 0.0% | 0.36 |  |
| San Jose, CA | VARCHAR | 0.0% | 0.38 |  |
| Scranton, PA | VARCHAR | 0.0% | 0.34 |  |
| Seattle, WA | VARCHAR | 0.0% |                . |  |
| Silver Spring, MD | VARCHAR | 0.0% | 0.38 |  |
| South Haven, MS | VARCHAR | 0.0% | 0.37 |  |
| Springfield, MA | VARCHAR | 0.0% | 0.36 |  |
| St. Louis, MO | VARCHAR | 0.0% | 0.36 |  |
| Stockton, CA | VARCHAR | 0.0% | 0.36 |  |
| Suffolk County, NY | VARCHAR | 0.0% |                . |  |
| Syracuse, NY | VARCHAR | 0.0% | 0.36 |  |
| Tampa, FL | VARCHAR | 0.0% | 0.38 |  |
| Toledo, OH | VARCHAR | 0.0% | 0.38 |  |
| Tucson, AZ | VARCHAR | 0.0% | 0.40 |  |
| Tulsa, OK | VARCHAR | 0.0% | 0.36 |  |
| Vancouver, WA | VARCHAR | 0.0% |                . |  |
| Virginia Beach, VA | VARCHAR | 0.0% | 0.39 |  |
| Visalia, CA | VARCHAR | 0.0% | 0.36 |  |
| Washington, DC | VARCHAR | 0.0% | 0.37 |  |
| Wichita, KS | VARCHAR | 0.0% | 0.38 |  |
| Wilmington, DE | VARCHAR | 0.0% | 0.38 |  |
| Worcester, MA | VARCHAR | 0.0% |                . |  |
| Youngstown, OH | VARCHAR | 0.0% | 0.38 |  |
| Description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME25-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA Fee Schedule File- OCT2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_d_1c225243ba73_6

DME25-D / Former CBA National Mail-Order DTS Fee Schedule- OCT2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 8

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4233 |  |
| Mod | VARCHAR | 0.0% | KL |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| Mod3 | VARCHAR | 0.0% |  |  |
| CATG | VARCHAR | 0.0% | IN |  |
| National Mail-Order | VARCHAR | 0.0% | 0.65 |  |
| Description | VARCHAR | 0.0% | Alkalin batt for glucose mon |  |
| blank_column_8 | VARCHAR | 0.0% |  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME25-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA National Mail-Order DTS Fee Schedule- OCT2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme25_d_1c225243ba73_9

DME25-D / Former CBA ZIP Code File- OCT2025.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,124

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| CBA State | VARCHAR | 0.0% | AL |  |
| CBA ZIP Code | VARCHAR | 0.0% | 00015 |  |
| CBA Name Short | VARCHAR | 0.0% | Aiken County, SC |  |
| CBA Name | VARCHAR | 0.0% | Aiken & Edgefield Counties, SC |  |
| Year/Qtr | VARCHAR | 0.0% | 202504 |  |
| source_edition | VARCHAR | 0.0% | DME25-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | Former CBA ZIP Code File- OCT2025.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme98_d_zip_fdd38b71ba73_4

DME98_D.zip / DME98ST.CSV - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 1,994

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| MOD | VARCHAR | 0.0% |  |  |
| MOD2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| CEILING | VARCHAR | 0.0% | $0.00  |  |
| FLOOR | VARCHAR | 0.0% | $0.00  |  |
| AL | VARCHAR | 0.0% | $0.00  |  |
| AR | VARCHAR | 0.0% | $0.00  |  |
| AZ | VARCHAR | 0.0% | $0.00  |  |
| CA | VARCHAR | 0.0% | $0.00  |  |
| CO | VARCHAR | 0.0% | $0.00  |  |
| CT | VARCHAR | 0.0% | $0.00  |  |
| DC | VARCHAR | 0.0% | $0.00  |  |
| DE | VARCHAR | 0.0% | $0.00  |  |
| FL | VARCHAR | 0.0% | $0.00  |  |
| GA | VARCHAR | 0.0% | $0.00  |  |
| IA | VARCHAR | 0.0% | $0.00  |  |
| ID | VARCHAR | 0.0% | $0.00  |  |
| IL | VARCHAR | 0.0% | $0.00  |  |
| IN | VARCHAR | 0.0% | $0.00  |  |
| KS | VARCHAR | 0.0% | $0.00  |  |
| KY | VARCHAR | 0.0% | $0.00  |  |
| LA | VARCHAR | 0.0% | $0.00  |  |
| MA | VARCHAR | 0.0% | $0.00  |  |
| MD | VARCHAR | 0.0% | $0.00  |  |
| ME | VARCHAR | 0.0% | $0.00  |  |
| MI | VARCHAR | 0.0% | $0.00  |  |
| MN | VARCHAR | 0.0% | $0.00  |  |
| MO | VARCHAR | 0.0% | $0.00  |  |
| MS | VARCHAR | 0.0% | $0.00  |  |
| MT | VARCHAR | 0.0% | $0.00  |  |
| NC | VARCHAR | 0.0% | $0.00  |  |
| ND | VARCHAR | 0.0% | $0.00  |  |
| NE | VARCHAR | 0.0% | $0.00  |  |
| NH | VARCHAR | 0.0% | $0.00  |  |
| NJ | VARCHAR | 0.0% | $0.00  |  |
| NM | VARCHAR | 0.0% | $0.00  |  |
| NV | VARCHAR | 0.0% | $0.00  |  |
| NY | VARCHAR | 0.0% | $0.00  |  |
| OH | VARCHAR | 0.0% | $0.00  |  |
| OK | VARCHAR | 0.0% | $0.00  |  |
| OR | VARCHAR | 0.0% | $0.00  |  |
| PA | VARCHAR | 0.0% | $0.00  |  |
| RI | VARCHAR | 0.0% | $0.00  |  |
| SC | VARCHAR | 0.0% | $0.00  |  |
| SD | VARCHAR | 0.0% | $0.00  |  |
| TN | VARCHAR | 0.0% | $0.00  |  |
| TX | VARCHAR | 0.0% | $0.00  |  |
| UT | VARCHAR | 0.0% | $0.00  |  |
| VA | VARCHAR | 0.0% | $0.00  |  |
| VT | VARCHAR | 0.0% | $0.00  |  |
| WA | VARCHAR | 0.0% | $0.00  |  |
| WI | VARCHAR | 0.0% | $0.00  |  |
| WV | VARCHAR | 0.0% | $0.00  |  |
| WY | VARCHAR | 0.0% | $0.00  |  |
| AK | VARCHAR | 0.0% | $0.00  |  |
| HI | VARCHAR | 0.0% | $0.00  |  |
| PR | VARCHAR | 0.0% | $0.00  |  |
| VI | VARCHAR | 0.0% | $0.00  |  |
| DESC | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME98_D.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME98ST.CSV |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme98_d_zip_fdd38b71ba73_5

DME98_D.zip / DMEQ3CHG.CSV - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 163

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | E0747 |  |
| MOD | VARCHAR | 0.0% | NU |  |
| CARR | VARCHAR | 0.0% | AK |  |
| CEILING | VARCHAR | 0.0% | $159.66  |  |
| FLOOR | VARCHAR | 0.0% | $135.71  |  |
| PRICE | VARCHAR | 0.0% | $159.66  |  |
| PRICE__7 | VARCHAR | 0.0% | $229.51  |  |
| DIFFERENCE | VARCHAR | 0.0% | $2,281.80  |  |
| source_edition | VARCHAR | 0.0% | DME98_D.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEQ3CHG.CSV |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme99_c_zip_2e9b2a864308_11

DME99_C.zip / DME4QCHG.CSV - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 318

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | K0531 |  |
| MOD | VARCHAR | 0.0% | NU |  |
| CARR | VARCHAR | 0.0% | AK |  |
| CATG | VARCHAR | 0.0% | CR |  |
| CATG__5 | VARCHAR | 0.0% |  |  |
| CEILING | VARCHAR | 0.0% | $215.48  |  |
| CEILING__7 | VARCHAR | 0.0% |  |  |
| FLOOR | VARCHAR | 0.0% | $183.16  |  |
| FLOOR__9 | VARCHAR | 0.0% |  |  |
| PRICECY | VARCHAR | 0.0% | $104.78  |  |
| PRICE | VARCHAR | 0.0% |  |  |
| DIFFERENCE | VARCHAR | 0.0% | $0.00  |  |
| source_edition | VARCHAR | 0.0% | DME99_C.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME4QCHG.CSV |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme99_c_zip_2e9b2a864308_13

DME99_C.zip / DME99ST.CSV - selected grid fee product; original CMS cells, suppression and blanks preserved as text (BIFF workbook mislabeled CSV; underlying numeric values represented with round-trip Python float text; original binary retained).

Rows: 2,010

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4214 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.0 |  |
| Floor | VARCHAR | 0.0% | 0.0 |  |
| AL | VARCHAR | 0.0% | 0.0 |  |
| AR | VARCHAR | 0.0% | 0.0 |  |
| AZ | VARCHAR | 0.0% | 0.0 |  |
| CA | VARCHAR | 0.0% | 0.0 |  |
| CO | VARCHAR | 0.0% | 0.0 |  |
| CT | VARCHAR | 0.0% | 0.0 |  |
| DC | VARCHAR | 0.0% | 0.0 |  |
| DE | VARCHAR | 0.0% | 0.0 |  |
| FL | VARCHAR | 0.0% | 0.0 |  |
| GA | VARCHAR | 0.0% | 0.0 |  |
| IA | VARCHAR | 0.0% | 0.0 |  |
| ID | VARCHAR | 0.0% | 0.0 |  |
| IL | VARCHAR | 0.0% | 0.0 |  |
| IN | VARCHAR | 0.0% | 0.0 |  |
| KS | VARCHAR | 0.0% | 0.0 |  |
| KY | VARCHAR | 0.0% | 0.0 |  |
| LA | VARCHAR | 0.0% | 0.0 |  |
| MA | VARCHAR | 0.0% | 0.0 |  |
| MD | VARCHAR | 0.0% | 0.0 |  |
| ME | VARCHAR | 0.0% | 0.0 |  |
| MI | VARCHAR | 0.0% | 0.0 |  |
| MN | VARCHAR | 0.0% | 0.0 |  |
| MO | VARCHAR | 0.0% | 0.0 |  |
| MS | VARCHAR | 0.0% | 0.0 |  |
| MT | VARCHAR | 0.0% | 0.0 |  |
| NC | VARCHAR | 0.0% | 0.0 |  |
| ND | VARCHAR | 0.0% | 0.0 |  |
| NE | VARCHAR | 0.0% | 0.0 |  |
| NH | VARCHAR | 0.0% | 0.0 |  |
| NJ | VARCHAR | 0.0% | 0.0 |  |
| NM | VARCHAR | 0.0% | 0.0 |  |
| NV | VARCHAR | 0.0% | 0.0 |  |
| NY | VARCHAR | 0.0% | 0.0 |  |
| OH | VARCHAR | 0.0% | 0.0 |  |
| OK | VARCHAR | 0.0% | 0.0 |  |
| OR | VARCHAR | 0.0% | 0.0 |  |
| PA | VARCHAR | 0.0% | 0.0 |  |
| RI | VARCHAR | 0.0% | 0.0 |  |
| SC | VARCHAR | 0.0% | 0.0 |  |
| SD | VARCHAR | 0.0% | 0.0 |  |
| TN | VARCHAR | 0.0% | 0.0 |  |
| TX | VARCHAR | 0.0% | 0.0 |  |
| UT | VARCHAR | 0.0% | 0.0 |  |
| VA | VARCHAR | 0.0% | 0.0 |  |
| VT | VARCHAR | 0.0% | 0.0 |  |
| WA | VARCHAR | 0.0% | 0.0 |  |
| WI | VARCHAR | 0.0% | 0.0 |  |
| WV | VARCHAR | 0.0% | 0.0 |  |
| WY | VARCHAR | 0.0% | 0.0 |  |
| AK | VARCHAR | 0.0% | 0.0 |  |
| HI | VARCHAR | 0.0% | 0.0 |  |
| PR | VARCHAR | 0.0% | 0.0 |  |
| VI | VARCHAR | 0.0% | 0.0 |  |
| Description | VARCHAR | 0.0% | 22 nf deep cycl acid battery |  |
| source_edition | VARCHAR | 0.0% | DME99_C.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME99ST.CSV |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme99_c_zip_2e9b2a864308_15

DME99_C.zip / DME2QCHG.CSV - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 318

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4265 |  |
| MOD | VARCHAR | 0.0% |  |  |
| CARR | VARCHAR | 0.0% | AK |  |
| CATG | VARCHAR | 0.0% | IN |  |
| CATG__5 | VARCHAR | 0.0% |  |  |
| CEILING | VARCHAR | 0.0% | 0 |  |
| CEILING__7 | VARCHAR | 0.0% |  |  |
| FLOOR | VARCHAR | 0.0% | 0 |  |
| FLOOR__9 | VARCHAR | 0.0% |  |  |
| PRICECY | VARCHAR | 0.0% | 0 |  |
| PRICE | VARCHAR | 0.0% |  |  |
| DIFFERENCE | VARCHAR | 0.0% | 0 |  |
| source_edition | VARCHAR | 0.0% | DME99_C.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2QCHG.CSV |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme99_c_zip_2e9b2a864308_2

DME99_C.zip / 99GAPCHG.CSV - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 889

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4614 |  |
| MOD | VARCHAR | 0.0% |  |  |
| CARR | VARCHAR | 0.0% | AK |  |
| CEILING | VARCHAR | 0.0% | $1,733.81  |  |
| FLOOR | VARCHAR | 0.0% | $1,300.36  |  |
| PRICECY | VARCHAR | 0.0% | $1,420.74  |  |
| PRICE | VARCHAR | 0.0% |  |  |
| DIFFERENCE | VARCHAR | 0.0% | $0.00  |  |
| blank_column_9 | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME99_C.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | 99GAPCHG.CSV |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme99_c_zip_2e9b2a864308_6

DME99_C.zip / DME3QCHG.CSV - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 266

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | E0457 |  |
| MOD | VARCHAR | 0.0% |  |  |
| CARR | VARCHAR | 0.0% | AK |  |
| CATG | VARCHAR | 0.0% | IN |  |
| CATG__5 | VARCHAR | 0.0% |  |  |
| CEILING | VARCHAR | 0.0% | $340.22  |  |
| CEILING__7 | VARCHAR | 0.0% |  |  |
| FLOOR | VARCHAR | 0.0% | $289.19  |  |
| FLOOR__9 | VARCHAR | 0.0% |  |  |
| PRICECY | VARCHAR | 0.0% | $26.88  |  |
| PRICE | VARCHAR | 0.0% |  |  |
| DIFFERENCE | VARCHAR | 0.0% | $0.00  |  |
| source_edition | VARCHAR | 0.0% | DME99_C.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME3QCHG.CSV |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme_16_b_0e23ced716fc_1

DME-16-B / DMERuralZIP_Q22016.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,283

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201602 |  |
| source_edition | VARCHAR | 0.0% | DME-16-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZIP_Q22016.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme_21ar_54d5e4da37e4_4

DME-21AR / DMEPEN_Jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 49

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | B4034 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| AL (NR) | VARCHAR | 0.0% | 0.39 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.39 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.38 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.38 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.39 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.39 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.38 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.38 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.39 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.39 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.38 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.39 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.39 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.39 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.38 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.39 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.39 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.39 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.38 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.39 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.39 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.38 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.38 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.39 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.39 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.39 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.38 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.38 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.39 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.38 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.38 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.38 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.38 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.39 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.38 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.38 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.38 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.39 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.39 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.38 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.39 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.38 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.39 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.39 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.39 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.38 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.39 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.39 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.39 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.48 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.48 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.48 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.48 |  |
| VI(R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME-21AR | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_Jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme_21ar_54d5e4da37e4_7

DME-21AR / DMEPOS_Jan.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 3,336

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| HCPCS | VARCHAR | 0.0% | A4216 |  |
| Mod | VARCHAR | 0.0% |  |  |
| Mod2 | VARCHAR | 0.0% |  |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | CR |  |
| Ceiling | VARCHAR | 0.0% | 0.00 |  |
| Floor | VARCHAR | 0.0% | 0.00 |  |
| AL (NR) | VARCHAR | 0.0% | 0.00 |  |
| AL (R) | VARCHAR | 0.0% | 0.00 |  |
| AR (NR) | VARCHAR | 0.0% | 0.00 |  |
| AR (R) | VARCHAR | 0.0% | 0.00 |  |
| AZ (NR) | VARCHAR | 0.0% | 0.00 |  |
| AZ (R) | VARCHAR | 0.0% | 0.00 |  |
| CA (NR) | VARCHAR | 0.0% | 0.00 |  |
| CA (R) | VARCHAR | 0.0% | 0.00 |  |
| CO (NR) | VARCHAR | 0.0% | 0.00 |  |
| CO (R) | VARCHAR | 0.0% | 0.00 |  |
| CT (NR) | VARCHAR | 0.0% | 0.00 |  |
| CT (R) | VARCHAR | 0.0% | 0.00 |  |
| DC (NR) | VARCHAR | 0.0% | 0.00 |  |
| DC (R) | VARCHAR | 0.0% | 0.00 |  |
| DE (NR) | VARCHAR | 0.0% | 0.00 |  |
| DE (R) | VARCHAR | 0.0% | 0.00 |  |
| FL (NR) | VARCHAR | 0.0% | 0.00 |  |
| FL (R) | VARCHAR | 0.0% | 0.00 |  |
| GA (NR) | VARCHAR | 0.0% | 0.00 |  |
| GA (R) | VARCHAR | 0.0% | 0.00 |  |
| IA (NR) | VARCHAR | 0.0% | 0.00 |  |
| IA (R) | VARCHAR | 0.0% | 0.00 |  |
| ID (NR) | VARCHAR | 0.0% | 0.00 |  |
| ID (R) | VARCHAR | 0.0% | 0.00 |  |
| IL (NR) | VARCHAR | 0.0% | 0.00 |  |
| IL (R) | VARCHAR | 0.0% | 0.00 |  |
| IN (NR) | VARCHAR | 0.0% | 0.00 |  |
| IN (R) | VARCHAR | 0.0% | 0.00 |  |
| KS (NR) | VARCHAR | 0.0% | 0.00 |  |
| KS (R) | VARCHAR | 0.0% | 0.00 |  |
| KY (NR) | VARCHAR | 0.0% | 0.00 |  |
| KY (R) | VARCHAR | 0.0% | 0.00 |  |
| LA (NR) | VARCHAR | 0.0% | 0.00 |  |
| LA (R) | VARCHAR | 0.0% | 0.00 |  |
| MA (NR) | VARCHAR | 0.0% | 0.00 |  |
| MA (R) | VARCHAR | 0.0% | 0.00 |  |
| MD (NR) | VARCHAR | 0.0% | 0.00 |  |
| MD (R) | VARCHAR | 0.0% | 0.00 |  |
| ME (NR) | VARCHAR | 0.0% | 0.00 |  |
| ME (R) | VARCHAR | 0.0% | 0.00 |  |
| MI (NR) | VARCHAR | 0.0% | 0.00 |  |
| MI (R) | VARCHAR | 0.0% | 0.00 |  |
| MN (NR) | VARCHAR | 0.0% | 0.00 |  |
| MN (R) | VARCHAR | 0.0% | 0.00 |  |
| MO (NR) | VARCHAR | 0.0% | 0.00 |  |
| MO (R) | VARCHAR | 0.0% | 0.00 |  |
| MS (NR) | VARCHAR | 0.0% | 0.00 |  |
| MS (R) | VARCHAR | 0.0% | 0.00 |  |
| MT (NR) | VARCHAR | 0.0% | 0.00 |  |
| MT (R) | VARCHAR | 0.0% | 0.00 |  |
| NC (NR) | VARCHAR | 0.0% | 0.00 |  |
| NC (R) | VARCHAR | 0.0% | 0.00 |  |
| ND (NR) | VARCHAR | 0.0% | 0.00 |  |
| ND (R) | VARCHAR | 0.0% | 0.00 |  |
| NE (NR) | VARCHAR | 0.0% | 0.00 |  |
| NE (R) | VARCHAR | 0.0% | 0.00 |  |
| NH (NR) | VARCHAR | 0.0% | 0.00 |  |
| NH (R) | VARCHAR | 0.0% | 0.00 |  |
| NJ (NR) | VARCHAR | 0.0% | 0.00 |  |
| NJ (R) | VARCHAR | 0.0% | 0.00 |  |
| NM (NR) | VARCHAR | 0.0% | 0.00 |  |
| NM (R) | VARCHAR | 0.0% | 0.00 |  |
| NV (NR) | VARCHAR | 0.0% | 0.00 |  |
| NV (R) | VARCHAR | 0.0% | 0.00 |  |
| NY (NR) | VARCHAR | 0.0% | 0.00 |  |
| NY (R) | VARCHAR | 0.0% | 0.00 |  |
| OH (NR) | VARCHAR | 0.0% | 0.00 |  |
| OH (R) | VARCHAR | 0.0% | 0.00 |  |
| OK (NR) | VARCHAR | 0.0% | 0.00 |  |
| OK (R) | VARCHAR | 0.0% | 0.00 |  |
| OR (NR) | VARCHAR | 0.0% | 0.00 |  |
| OR (R) | VARCHAR | 0.0% | 0.00 |  |
| PA (NR) | VARCHAR | 0.0% | 0.00 |  |
| PA (R) | VARCHAR | 0.0% | 0.00 |  |
| RI (NR) | VARCHAR | 0.0% | 0.00 |  |
| RI (R) | VARCHAR | 0.0% | 0.00 |  |
| SC (NR) | VARCHAR | 0.0% | 0.00 |  |
| SC (R) | VARCHAR | 0.0% | 0.00 |  |
| SD (NR) | VARCHAR | 0.0% | 0.00 |  |
| SD (R) | VARCHAR | 0.0% | 0.00 |  |
| TN (NR) | VARCHAR | 0.0% | 0.00 |  |
| TN (R) | VARCHAR | 0.0% | 0.00 |  |
| TX (NR) | VARCHAR | 0.0% | 0.00 |  |
| TX (R) | VARCHAR | 0.0% | 0.00 |  |
| UT (NR) | VARCHAR | 0.0% | 0.00 |  |
| UT (R) | VARCHAR | 0.0% | 0.00 |  |
| VA (NR) | VARCHAR | 0.0% | 0.00 |  |
| VA (R) | VARCHAR | 0.0% | 0.00 |  |
| VT (NR) | VARCHAR | 0.0% | 0.00 |  |
| VT (R) | VARCHAR | 0.0% | 0.00 |  |
| WA (NR) | VARCHAR | 0.0% | 0.00 |  |
| WA (R) | VARCHAR | 0.0% | 0.00 |  |
| WI (NR) | VARCHAR | 0.0% | 0.00 |  |
| WI (R) | VARCHAR | 0.0% | 0.00 |  |
| WV (NR) | VARCHAR | 0.0% | 0.00 |  |
| WV (R) | VARCHAR | 0.0% | 0.00 |  |
| WY (NR) | VARCHAR | 0.0% | 0.00 |  |
| WY (R) | VARCHAR | 0.0% | 0.00 |  |
| AK (NR) | VARCHAR | 0.0% | 0.00 |  |
| AK (R) | VARCHAR | 0.0% | 0.00 |  |
| HI (NR) | VARCHAR | 0.0% | 0.00 |  |
| HI (R) | VARCHAR | 0.0% | 0.00 |  |
| PR (NR) | VARCHAR | 0.0% | 0.00 |  |
| PR (R) | VARCHAR | 0.0% | 0.00 |  |
| VI (NR) | VARCHAR | 0.0% | 0.00 |  |
| VI (R) | VARCHAR | 0.0% | 0.00 |  |
| Description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME-21AR | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Jan.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dme_rural_zip_and_formats_83c0058534a0_6

DME_Rural Zip and Formats / DMERuralZIP.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 16,285

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| STATE | VARCHAR | 0.0% | AL |  |
| DMEPOS RURAL ZIP CODE | VARCHAR | 0.0% | 01223 |  |
| YEAR/QTR | VARCHAR | 0.0% | 201504 |  |
| source_edition | VARCHAR | 0.0% | DME_Rural Zip and Formats | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMERuralZIP.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_dmepos2011_l3660_l3670_l3675_5b5b46693dfb_2

DMEPOS2011_ L3660_L3670_L3675 / DMEPOS2011 L3660 L3670 L3675 Pricing.csv - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 53

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| blank_column_1 | VARCHAR | 0.0% | AK |  |
| JURIS | VARCHAR | 0.0% | D |  |
| CATG | VARCHAR | 0.0% | PO |  |
| L3660 | VARCHAR | 0.0% | $100.22  |  |
| L3670 | VARCHAR | 0.0% | $105.08  |  |
| L3675 | VARCHAR | 0.0% | $141.00  |  |
| source_edition | VARCHAR | 0.0% | DMEPOS2011_ L3660_L3670_L3675 | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS2011 L3660 L3670 L3675 Pricing.csv |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## fees_l_code_pricing_update_zip_055710a95afa_2

L-Code-Pricing-Update.zip / L Code Pricing Update.txt - selected grid fee product; original CMS cells, suppression and blanks preserved as text (utf-8-sig).

Rows: 53

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| blank_column_1 | VARCHAR | 0.0% | AK |  |
| JURIS | VARCHAR | 0.0% | L |  |
| CATG | VARCHAR | 0.0% | PO |  |
| L8680 | VARCHAR | 0.0% | $0.00  |  |
| L8682 | VARCHAR | 0.0% | $0.00  |  |
| L8683 | VARCHAR | 0.0% | $0.00  |  |
| L8684 | VARCHAR | 0.0% | $0.00  |  |
| L8685 | VARCHAR | 0.0% | $0.00  |  |
| L8686 | VARCHAR | 0.0% | $0.00  |  |
| L8687 | VARCHAR | 0.0% | $0.00  |  |
| L8688 | VARCHAR | 0.0% | $0.00  |  |
| source_edition | VARCHAR | 0.0% | L-Code-Pricing-Update.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | L Code Pricing Update.txt |  |
| source_row | VARCHAR | 0.0% | 10 |  |

## member_aliases

Alias ledger: byte-identical members published under multiple CMS downloads and verified workbook representations of selected CSVs. Aliases are never double-counted as coverage.

Rows: 15

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| kind | VARCHAR | 0.0% | byte_identical_member |  |
| edition | VARCHAR | 0.0% | 2010 DME Fee Schedule  V2 |  |
| member | VARCHAR | 0.0% | DME JULY 2010 PUF JUNE 18 2010.txt |  |
| member_sha256 | VARCHAR | 0.0% | 09e0806a0690fbc8303563d798ee0d5a1659f780af6d5239689d2f7bbe4f272b |  |
| canonical_table | VARCHAR | 0.0% | fees_2010_dme_fee_schedule_v2_55ae42ea7378_2 |  |
| reason | VARCHAR | 0.0% | Byte-identical CSV in the same named source edition |  |

## releases

Edition catalog with explicit release keys. quarter_if_standard is stated only for plain A-D editions; revision/special editions (R, CARES, IFC, ...) keep their title verbatim.

Rows: 107

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| edition | VARCHAR | 0.0% | 2010 DME Fee Schedule  V2 |  |
| release_year | INTEGER | 1.9% | 1998 |  |
| release_letter | VARCHAR | 29.0% | A |  |
| quarter_if_standard | VARCHAR | 29.0% | Q1 (January) |  |
| landing_page | VARCHAR | 0.0% | https://www.cms.gov/medicare/medicare-fee-for-service-payment/dmeposfeesched/... |  |

## source_members

Complete member census of all 125 archives: every file in every ZIP with its sha256 and an explicit disposition (selected table, alias, reviewed TXT variant, document, retained alternative format).

Rows: 1,210

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| edition | VARCHAR | 0.0% | 2010 DME Fee Schedule  V2 |  |
| archive_tag | VARCHAR | 0.0% | 007c3f301d73 |  |
| member | VARCHAR | 0.0% | 99GAPCHG.CSV |  |
| member_bytes | VARCHAR | 0.0% | 0 |  |
| member_sha256 | VARCHAR | 0.0% | 00101657894dfb9903c92c5531239d7f00dd46a60796c67e635051cbda6d408b |  |
| disposition | VARCHAR | 0.0% | byte_identical_grid_alias |  |
| txt_classification | VARCHAR | 0.0% |  |  |
| detail | VARCHAR | 0.0% | 2026 grid/workbook products are published in the live cms-dmepos-fees-2026 da... |  |

## sources

One row per pinned CMS download in the recovered 2026-11-29 official inventory (107 edition pages / 125 ZIPs). archive_sha256 is the retrieved hash, verified equal to the pre-cleanup source locks.

Rows: 125

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| edition | VARCHAR | 0.0% | 2010 DME Fee Schedule  V2 |  |
| landing_page | VARCHAR | 0.0% | https://www.cms.gov/medicare/medicare-fee-for-service-payment/dmeposfeesched/... |  |
| url | VARCHAR | 0.0% | https://www.cms.gov/files/zip/dme-21ar.zip |  |
| archive_tag | VARCHAR | 0.0% | 007c3f301d73 |  |
| archive_bytes | BIGINT | 0.0% | 1081913 |  |
| archive_sha256 | VARCHAR | 0.0% | 00c953ff4add3682020ba1b3d2eec4f5e2a873de4935bac489a5660c94987add |  |
| retrieved_utc | VARCHAR | 0.0% | 2026-12-21T05:05:05.249097+00:00 |  |
| matches_pinned_2026_11_29_lock | BOOLEAN | 0.0% | true |  |
| components | VARCHAR | 0.0% | grid |  |

## text_007c3f301d73_bc62afdba9

DME13_B.zip / DME2013 APR.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2013); exact source bytes round-trip verified.

Rows: 158,417

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2013 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME13_B.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2013 APR.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_057b00beb8bd_be3ede6086

DME26-C / DMEPOS_JUL.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2026); exact source bytes round-trip verified.

Rows: 187,143

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2026 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME26-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JUL.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% |  |  |

## text_088235f3f468_4fe90624ad

d05_Jan_d.zip / d05_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2005); exact source bytes round-trip verified.

Rows: 131,864

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2005 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_d.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_08d40db6cb52_0b807cf238

D06_JAN_D.zip / d06_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2006); exact source bytes round-trip verified.

Rows: 137,535

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2006 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_D.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_1076976ba37a_1c29436e5d

DME14_A / DME2014 Jan_v3.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2014); exact source bytes round-trip verified.

Rows: 159,212

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2014 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME14_A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2014 Jan_v3.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_15d874fd6d60_7cff4078ae

DME11_A / DME2011JAN.TXT - tilde-delimited long-record fee file (16-field CMS layout, source years 2011); exact source bytes round-trip verified.

Rows: 158,258

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2011 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME11_A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2011JAN.TXT |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_160b932d44e4_27c60e343d

D09_JanR.zip / d09_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2009); exact source bytes round-trip verified.

Rows: 158,894

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2009 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | D09_JanR.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d09_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_19dd94001e3f_120b3a220c

d06_jan_r.zip / D06_JAN.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2006); exact source bytes round-trip verified.

Rows: 136,051

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2006 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | d06_jan_r.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | D06_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_1a864c2ca749_4fe90624ad

d05_Jan_b3.zip / d05_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2005); exact source bytes round-trip verified.

Rows: 127,571

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2005 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_b3.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_1bd840662d9b_326e892404

D06_JAN_C2.zip / d06_jan2.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2006); exact source bytes round-trip verified.

Rows: 137,323

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2006 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_C2.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan2.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_1c225243ba73_dfb80d880f

DME25-D / DMEPOS25_Oct.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2025); exact source bytes round-trip verified.

Rows: 186,136

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2025 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME25-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS25_Oct.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_24de1983d604_18fe5951f5

DME17-B / DMEPOS_PUBLIC_PC2_V0223_V2.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2017); exact source bytes round-trip verified.

Rows: 154,018

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2017 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 1 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME17-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_PUBLIC_PC2_V0223_V2.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_257a6a8b5aa5_048fae9eee

DME26-D / DMEPOS_OCT.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2026); exact source bytes round-trip verified.

Rows: 187,514

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2026 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME26-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_OCT.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_2859f2212b83_9b601b7200

DME15-C / DME2015_July.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2015); exact source bytes round-trip verified.

Rows: 152,163

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2015 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME15-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2015_July.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_2886030d7890_048fae9eee

DME23-D / DMEPOS_OCT.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2023); exact source bytes round-trip verified.

Rows: 178,716

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2023 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME23-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_OCT.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_28fa18c3615a_650427bf64

DME17-A / DME2017_JAN_12222016.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2017); exact source bytes round-trip verified.

Rows: 170,342

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2017 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 1 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME17-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2017_JAN_12222016.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_28fa18c3615a_f879a0a1d8

DME17-A / DMEPEN_JAN_12222016.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2017); exact source bytes round-trip verified.

Rows: 2,385

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2017 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.30      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME17-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN_12222016.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_2b2583d6e336_dab0e72db9

DME13_A.zip / DME2013 JAN.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2013); exact source bytes round-trip verified.

Rows: 158,417

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2013 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME13_A.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2013 JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_2ff89caac3c0_5cd1c1e74b

DME14_B / DME2014 APR_V4.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2014); exact source bytes round-trip verified.

Rows: 152,110

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2014 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% |    |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME14_B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2014 APR_V4.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_34cdbb157bf2_22659b411a

DME23-A / DMEPOS_Jan.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2023); exact source bytes round-trip verified.

Rows: 177,921

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2023 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME23-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_34cdbb157bf2_c8da9df692

DME23-A / DMEPEN_Jan.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2023); exact source bytes round-trip verified.

Rows: 2,597

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2023 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.44      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME23-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_Jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_36bc2f19b2df_a46fac02e9

DME20-CARES / DMEPOS_CARES.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2020); exact source bytes round-trip verified.

Rows: 171,349

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2020 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% |    |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% |    |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% |           |  |
| floor | VARCHAR | 0.0% |           |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% |   |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME20-CARES | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_CARES.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_36bc2f19b2df_ef56f37998

DME20-CARES / DMEPEN_CARES.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2020); exact source bytes round-trip verified.

Rows: 2,544

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2020 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.38      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME20-CARES | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_CARES.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_39e01a877a05_0095dc972d

DME10_OCT / DME OCT 2010 Release.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2010); exact source bytes round-trip verified.

Rows: 158,470

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2010 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME10_OCT | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME OCT 2010 Release.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_3d1319ba892f_a1648df14d

D07_JAN_R.zip / d07_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2007); exact source bytes round-trip verified.

Rows: 140,132

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2007 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% |           |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | D07_JAN_R.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d07_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_3dc6aab85704_048fae9eee

DME19-D / DMEPOS_OCT.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2019); exact source bytes round-trip verified.

Rows: 171,349

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2019 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% |    |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% |    |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% |           |  |
| floor | VARCHAR | 0.0% |           |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME19-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_OCT.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_42ed9fa0a608_46c5647a00

DME20-A / DMEPEN_JAN.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2020); exact source bytes round-trip verified.

Rows: 2,544

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2020 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME20-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_42ed9fa0a608_cc002a7696

DME20-A / DMEPOS_JAN.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2020); exact source bytes round-trip verified.

Rows: 171,349

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2020 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% |    |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% |    |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% |           |  |
| floor | VARCHAR | 0.0% |           |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME20-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_47a54d24b6c1_84ddb8573f

DME22-D / DMEPOS_Oct.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2022); exact source bytes round-trip verified.

Rows: 177,921

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2022 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% |   |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME22-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Oct.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_48d9338b9d30_6e11f43c72

D08_Jan_C.zip / d08_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2008); exact source bytes round-trip verified.

Rows: 139,526

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2008 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 00 |  |
| floor | VARCHAR | 0.0% |  |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% |  |  |
| gap_fill_indicator | VARCHAR | 0.0% |  |  |
| pricing_change_indicator | VARCHAR | 0.0% |  |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D08_Jan_C.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d08_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |
| source_truncated_trailing_fields | VARCHAR | 0.0% | 0 |  |

## text_4c67d09b48a7_46c5647a00

DME18-A / DMEPEN_JAN.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2018); exact source bytes round-trip verified.

Rows: 2,385

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2018 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.30      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME18-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_4c67d09b48a7_cc002a7696

DME18-A / DMEPOS_JAN.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2018); exact source bytes round-trip verified.

Rows: 155,078

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2018 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 1 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME18-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_4df6d28cae26_33fed5111d

DME21-B / DMEPEN_Apr.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2021); exact source bytes round-trip verified.

Rows: 2,597

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2021 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.38      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME21-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_Apr.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_4df6d28cae26_790b3da305

DME21-B / DMEPOS_Apr.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2021); exact source bytes round-trip verified.

Rows: 176,808

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2021 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME21-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Apr.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_4f40c0439259_46c5647a00

DME25-A / DMEPEN_JAN.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2025); exact source bytes round-trip verified.

Rows: 2,650

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2025 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME25-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_4f40c0439259_cc002a7696

DME25-A / DMEPOS_JAN.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2025); exact source bytes round-trip verified.

Rows: 184,811

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2025 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME25-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_54d5e4da37e4_22659b411a

DME-21AR / DMEPOS_Jan.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2021); exact source bytes round-trip verified.

Rows: 176,808

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2021 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME-21AR | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_55e0cfbc4c53_6bf8d0d782

DME16-A / DME2016_JAN_V1208.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2016); exact source bytes round-trip verified.

Rows: 153,064

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2016 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME16-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2016_JAN_V1208.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_55e0cfbc4c53_fc16b12253

DME16-A / DMEPEN_JAN_V1208.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2016); exact source bytes round-trip verified.

Rows: 2,756

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2016 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.45      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME16-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN_V1208.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_56cef7d76ce6_0b807cf238

D06_JAN_F.zip / d06_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2006); exact source bytes round-trip verified.

Rows: 140,768

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2006 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_F.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_5f961197a35a_0b807cf238

D06_JAN_B.zip / d06_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2006); exact source bytes round-trip verified.

Rows: 136,263

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2006 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_B.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_734922e75828_46c5647a00

DME19-A / DMEPEN_JAN.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2019); exact source bytes round-trip verified.

Rows: 2,544

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2019 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME19-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_734922e75828_cc002a7696

DME19-A / DMEPOS_JAN.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2019); exact source bytes round-trip verified.

Rows: 342,168

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2019 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% |    |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% |    |  |
| state | VARCHAR | 0.0% | AK (NR) | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% |           |  |
| floor | VARCHAR | 0.0% |           |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME19-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_7646c4c4cb2c_90db17dd95

DME18-B / DMEPOS_APR.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2018); exact source bytes round-trip verified.

Rows: 155,608

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2018 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 1 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME18-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_APR.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_799c8cd5178c_4fe90624ad

d05_Jan_c.zip / d05_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2005); exact source bytes round-trip verified.

Rows: 130,592

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2005 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_c.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_7ac3037e756a_20d5f3ca10

DME24-C / DMEPOS_Jul.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2024); exact source bytes round-trip verified.

Rows: 183,327

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2024 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME24-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Jul.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_7c87b749f39a_22659b411a

DME21-A / DMEPOS_Jan.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2021); exact source bytes round-trip verified.

Rows: 176,808

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2021 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME21-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_7c87b749f39a_c8da9df692

DME21-A / DMEPEN_Jan.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2021); exact source bytes round-trip verified.

Rows: 2,597

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2021 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.38      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME21-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_Jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_7f653eb16127_464cfa818d

DME15-A / DME2015_JAN_V1125.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2015); exact source bytes round-trip verified.

Rows: 152,269

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2015 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME15-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2015_JAN_V1125.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_80f0dbab2530_4fe90624ad

d05_Janr2.zip / d05_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2005); exact source bytes round-trip verified.

Rows: 127,412

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2005 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | d05_Janr2.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_83226d3baeb1_c230627850

DME13-C / DME2013 JUL.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2013); exact source bytes round-trip verified.

Rows: 158,470

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2013 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME13-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2013 JUL.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_88ffa76413ab_08669413b6

DME15-D / DME2015_October.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2015); exact source bytes round-trip verified.

Rows: 153,117

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2015 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME15-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2015_October.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_89a13b89f01f_431efa7d32

DME20-C / DMEPOS20_JUL.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2020); exact source bytes round-trip verified.

Rows: 176,967

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2020 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% |    |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% |    |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% |           |  |
| floor | VARCHAR | 0.0% |           |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% |   |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME20-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS20_JUL.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_89a13b89f01f_c859ca110f

DME20-C / DMEPEN20_JUL.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2020); exact source bytes round-trip verified.

Rows: 2,597

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2020 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.38      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME20-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN20_JUL.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_8b4c6e43ffd0_46c5647a00

DME24-A / DMEPEN_JAN.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2024); exact source bytes round-trip verified.

Rows: 2,597

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2024 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME24-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_8b4c6e43ffd0_cc002a7696

DME24-A / DMEPOS_JAN.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2024); exact source bytes round-trip verified.

Rows: 182,691

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2024 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% |   |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME24-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_8c03fb1d5113_0b807cf238

D06_JAN_H.zip / d06_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2006); exact source bytes round-trip verified.

Rows: 140,768

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2006 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_H.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_8d31be8a219b_06edd12f7b

2010 DME Fee Schedule  V2 / DME JULY 2010 PUF JUNE 18 2010.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2010); exact source bytes round-trip verified.

Rows: 158,470

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2010 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | 2010 DME Fee Schedule  V2 | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME JULY 2010 PUF JUNE 18 2010.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_90e7e141eda2_4eb98a2c38

d10_janR / d10_janR.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2010); exact source bytes round-trip verified.

Rows: 158,470

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2010 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | d10_janR | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d10_janR.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_94d4aae4d8d8_0b807cf238

d06_jan.zip / d06_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2006); exact source bytes round-trip verified.

Rows: 136,104

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2006 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | d06_jan.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_9716ff33d7b4_321a9e3d56

DME25-B / DMEPOS25_APR.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2025); exact source bytes round-trip verified.

Rows: 186,083

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2025 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME25-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS25_APR.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_9b49d80dc39c_27c60e343d

D09_Jan_C / d09_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2009); exact source bytes round-trip verified.

Rows: 158,894

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2009 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | D09_Jan_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d09_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_9b8dc1a8691a_6e11f43c72

D08_JANR2.zip / d08_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2008); exact source bytes round-trip verified.

Rows: 139,443

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2008 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | D08_JANR2.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d08_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_9d16378626e3_be3ede6086

DME18-C / DMEPOS_JUL.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2018); exact source bytes round-trip verified.

Rows: 170,766

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2018 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME18-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JUL.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_9ee9d694e356_9c977034a7

DME19_B / DME19_APR.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2019); exact source bytes round-trip verified.

Rows: 170,925

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2019 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% |   |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME19_B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME19_APR.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_9fb488023d8e_048fae9eee

DME24-D / DMEPOS_OCT.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2024); exact source bytes round-trip verified.

Rows: 184,122

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2024 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME24-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_OCT.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_a646dff868c0_c606f65977

DME26-A / DMEPOS26_JAN.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2026); exact source bytes round-trip verified.

Rows: 186,295

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2026 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% |   |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME26-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS26_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_a646dff868c0_dbc00b3425

DME26-A / DMEPEN26_JAN.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2026); exact source bytes round-trip verified.

Rows: 2,650

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2026 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods           |  |
| source_edition | VARCHAR | 0.0% | DME26-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN26_JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_ad1fcd32c339_4fe90624ad

d05_Jan_r.zip / d05_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2005); exact source bytes round-trip verified.

Rows: 127,412

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2005 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_r.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_b35c4548fa31_0b807cf238

D06_JAN_I.zip / d06_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2006); exact source bytes round-trip verified.

Rows: 140,768

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2006 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% |           |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D06_JAN_I.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d06_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_b379da0d4de5_bf27ce361a

DME22-R / DMEPOS_Nov.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2022); exact source bytes round-trip verified.

Rows: 177,921

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2022 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% |   |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME22-R | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Nov.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_b4f545b71935_4fe90624ad

d05_Jand.zip / d05_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2005); exact source bytes round-trip verified.

Rows: 126,776

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2005 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 2 pc drainable ost pouch |  |
| source_edition | VARCHAR | 0.0% | d05_Jand.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_b7537e8ae7b2_3827333983

DME25-C / DMEPOS25_JUL.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2025); exact source bytes round-trip verified.

Rows: 186,083

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2025 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME25-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS25_JUL.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_b7537e8ae7b2_dc9f7fa92b

DME25-C / DMEPEN25_JUL.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2025); exact source bytes round-trip verified.

Rows: 2,650

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2025 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods           |  |
| source_edition | VARCHAR | 0.0% | DME25-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN25_JUL.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_b7c8c3ee8ed7_a1648df14d

D07_Jan_C / d07_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2007); exact source bytes round-trip verified.

Rows: 140,026

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2007 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | D07_Jan_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d07_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_b866d4cd6cb8_90db17dd95

DME26-B / DMEPOS_APR.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2026); exact source bytes round-trip verified.

Rows: 187,143

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2026 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME26-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_APR.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_bfc4cc5c2746_790b3da305

DME23-B / DMEPOS_Apr.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2023); exact source bytes round-trip verified.

Rows: 178,451

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2023 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME23-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Apr.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_c7143ed0d8b7_84ddb8573f

DME21-D / DMEPOS_Oct.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2021); exact source bytes round-trip verified.

Rows: 176,808

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2021 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME21-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Oct.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_cba11b35dcd0_aaf8d90df0

DME12_A / DME2012 JAN.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2012); exact source bytes round-trip verified.

Rows: 158,311

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2012 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME12_A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2012 JAN.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_ce0b1aa9c713_c0056afdae

DME11_C / DME11_JULY.TXT - tilde-delimited long-record fee file (16-field CMS layout, source years 2011); exact source bytes round-trip verified.

Rows: 158,152

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2011 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME11_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME11_JULY.TXT |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_dbce01b2ed30_7bfe31e0d4

DME10_C / DME JULY 2010 PUF MAY 25 2010.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2010); exact source bytes round-trip verified.

Rows: 158,470

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2010 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | DME10_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME JULY 2010 PUF MAY 25 2010.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_dc50fc31a74a_3e88aead3b

DME12_C / DME2012 JUL.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2012); exact source bytes round-trip verified.

Rows: 158,311

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2012 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME12_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2012 JUL.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_e00246a62997_4fe90624ad

d05_Jan_b.zip / d05_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2005); exact source bytes round-trip verified.

Rows: 127,359

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2005 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | d05_Jan_b.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d05_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_e5983de62f9d_be3ede6086

DME19-C / DMEPOS_JUL.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2019); exact source bytes round-trip verified.

Rows: 171,296

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2019 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% |    |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% |    |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% |           |  |
| floor | VARCHAR | 0.0% |           |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% |   |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME19-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_JUL.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_e69da070eef8_9845a441e4

DME17-C / DME2017_JUL_V0620.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2017); exact source bytes round-trip verified.

Rows: 154,230

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2017 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME17-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2017_JUL_V0620.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_e9d00c7f3d2f_0208f2ae94

DME16-C / DMEP2 PUBLIC_2016_CURES RERUN_V0426.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2016); exact source bytes round-trip verified.

Rows: 168,752

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2016 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME16-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEP2 PUBLIC_2016_CURES RERUN_V0426.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_e9d00c7f3d2f_e737c54465

DME16-C / DMEPENP2 PUBLIC_2016_CURES RERUN_V0418.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2016); exact source bytes round-trip verified.

Rows: 2,756

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2016 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.44      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME16-C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPENP2 PUBLIC_2016_CURES RERUN_V0418.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_f0d9b2520b13_22659b411a

DME22-A / DMEPOS_Jan.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2022); exact source bytes round-trip verified.

Rows: 176,861

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2022 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME22-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_Jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_f0d9b2520b13_c8da9df692

DME22-A / DMEPEN_Jan.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2022); exact source bytes round-trip verified.

Rows: 2,597

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2022 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.40      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME22-A | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_Jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_f45e4398b6b0_90db17dd95

DME24-B / DMEPOS_APR.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2024); exact source bytes round-trip verified.

Rows: 183,327

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2024 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | 1 pc ost pou w built-in conv |  |
| source_edition | VARCHAR | 0.0% | DME24-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_APR.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_f45e4398b6b0_e2cc614cc9

DME24-B / DMEPEN_APR.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2024); exact source bytes round-trip verified.

Rows: 2,809

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2024 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME24-B | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPEN_APR.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_f6bc8efe2f54_a83ef29c42

DME18-IFC / DMEPOS_IFC.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2018); exact source bytes round-trip verified.

Rows: 170,766

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2018 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME18-IFC | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_IFC.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_f6bc8efe2f54_dec40f0a82

DME18-IFC / PEN_IFC.txt - tilde-delimited long-record fee file (9-field CMS layout, source years 2018); exact source bytes round-trip verified.

Rows: 2,544

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2018 |  |
| hcpcs | VARCHAR | 0.0% | B4034 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00      |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% | Ef blenderized foods |  |
| source_edition | VARCHAR | 0.0% | DME18-IFC | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | PEN_IFC.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_f8a7281cd5b1_ddc2007c7f

DME14_C / DME2014 OCT.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2014); exact source bytes round-trip verified.

Rows: 152,216

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2014 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME14_C | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DME2014 OCT.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_f9d2f243cd11_048fae9eee

DME17-D / DMEPOS_OCT.txt - tilde-delimited long-record fee file (17-field CMS layout, source years 2017); exact source bytes round-trip verified.

Rows: 154,177

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2017 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% |   |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK      | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| rural_indicator | VARCHAR | 0.0% |   |  |
| short_description | VARCHAR | 0.0% |  |  |
| source_edition | VARCHAR | 0.0% | DME17-D | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | DMEPOS_OCT.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |

## text_fed89903f9a7_a1648df14d

D07_JAN.zip / d07_jan.txt - tilde-delimited long-record fee file (16-field CMS layout, source years 2007); exact source bytes round-trip verified.

Rows: 140,132

| Column | Type | Nulls | Example | Join |
|--------|------|-------|---------|------|
| year | VARCHAR | 0.0% | 2007 |  |
| hcpcs | VARCHAR | 0.0% | A4216 | HCPCS code; joins across fee tables and other DMEPOS datasets |
| modifier | VARCHAR | 0.0% |    |  |
| second_modifier | VARCHAR | 0.0% |    |  |
| jurisdiction | VARCHAR | 0.0% | D |  |
| category | VARCHAR | 0.0% | CR |  |
| status | VARCHAR | 0.0% | A |  |
| region | VARCHAR | 0.0% | 00 |  |
| state | VARCHAR | 0.0% | AK    | two-letter state/territory code as published |
| original_base_year_fee | VARCHAR | 0.0% | 000000.00 |  |
| ceiling | VARCHAR | 0.0% | 000000.00 |  |
| floor | VARCHAR | 0.0% | 000000.00 |  |
| updated_fee_schedule_amount | VARCHAR | 0.0% | 000000.00 |  |
| gap_fill_indicator | VARCHAR | 0.0% | 0 |  |
| pricing_change_indicator | VARCHAR | 0.0% | 0 |  |
| short_description | VARCHAR | 0.0% | 12-24hr sealed lead acid |  |
| source_edition | VARCHAR | 0.0% | D07_JAN.zip | joins releases.edition and sources.edition |
| source_member | VARCHAR | 0.0% | d07_jan.txt |  |
| source_row | VARCHAR | 0.0% | 1 |  |
| source_line_ending | VARCHAR | 0.0% | 
 |  |
