# Project1
Computational Methods Project 1

# Team Name:
The Analysts

# Contributors:
Maddie Mastrosimone & Alyssa Tucker

# Objective and Motivation:
The data set chosen was 2025 Disability Compensation Recipient by Country. We chose this dataset as we felt it would be good analysis to examine countries and their veteran program recipients. The dataset contains the FIPS code, country name, state name, total disability compensation recipients, SCD (service-connected-disability) ratings from 0-20%, 30-40%, 50-60%, 70-90% and 100%. The dataset also contains the ages of recipients from 17-44, 45-64, 65 plus years and gender male or female. The dataset was collected by the national Center for Veterans Analysis and Statistics, by estimating results from looking at different sources. These sources include Department of Veterans Affairs, Office of Information and Technology, USVETS25 data, Veterans Benefits Administration VETSNET FY 2025 compensation data, and Melissa Data (September 2025) geography data. This data was collected to create veteran statistics and analysis. The information that will be useful will be recipient quantities, ages, gender, states, and countries as they will allow us to perform demographic results compared to the number of disability recipients.

Question 1: Does Texas or Florida have the higher number of recorded female disability recipients, and which has the higher number of male recipients?

Question 2: Are female disability-compensation percentages higher than male percentages in every U.S. state?

Null hypothesis (H0): Female disability percentages will be higher than male percentages in every U.S. state.
Alternative hypothesis (Ha): At least one state has a female percentage less than or equal to its male percentage.

Question 3: Do ages 45-64 or 65+ have the highest number of recipients across all countries? This question is interesting as we are going to compare demographics of compensated veterans to better understand veteran programs outside of the college scope. By receiving these demographics we are going to be able to continue through more research to understand why certain age groups have higher numbers of compensated individuals than others.

# Implementation Details:
To answer Question 1, we sum female and male disability recipients for Texas and Florida and compare the totals in separate female and male bar graphs.

To answer Question 2, we divide each state's female and male recipient totals by the corresponding female and male veteran populations from the supplied population CSV files. A grouped state-by-state graph compares those percentages and shows whether the female percentage is higher in every state. The null hypothesis is that the female percentage is higher in every state; the alternative is that at least one state's female percentage is less than or equal to its male percentage.

![alt text](image.png)
Figure 1. Female disability compensation recipients in Texas and Florida


![alt text](image-1.png)
Figure 2. Male disability compensation recipients in Texas and Florida graph

To answer Question 3, we will use the three age categories provided in the dataset: 17–44, 45–64, and 65 years or older. We will calculate the total number of recipients in each category and create a bar graph to compare the results. We expect the distribution to vary between age groups, allowing us to identify which age category contains the largest number of recipients.

![alt text](image-2.png)
Figure 3. Disability compensation recipients by age group graph

# Results
Question 1: Texas has more recorded female and male recipients than Florida.
Question 2: The null hypothesis is not met; female disability percentages are not higher in every state.
Question 3: Ages 65 and older have more recipients than ages 45-64.

# Conclusions
Texas has more recorded female and male recipients than Florida. The null hypothesis that female disability percentages are higher in every state is not met. Veterans age 65 and older have more recipients than those age 45-64.

# Actions to be completed
Read CSV File
Identify differnet columns and rows
Compare female and male Texas and Florida recipients
Compare female and male disability percentages by state
Evaluate the question 2 hypotheses
Compare ages 45-64 and 65+ recipients
Find the awnser to question 3

# References
James Madison University, “Sub-Task Assignment Materials,” Canvas course file, 2026. [Online]. Available: https://canvas.jmu.edu/courses/2193471/files/197991081?wrap=1 . [Accessed: Oct. 30, 2026].

JMU Engineering, “ENGR315-fa2026-student,” GitHub repository, James Madison University, Fall 2026. [Online]. Available: https://github.com/JMU-Engineering/ENGR315-fa2026-student . [Accessed: Oct. 30, 2026].

U.S. Department of Veterans Affairs, “FY 2025 Disability Compensation Recipients by County,” Data.gov, May 13, 2026. [Online]. Available: https://catalog.data.gov/dataset/fy-2025-disability-compensation-recipients-by-county . [Accessed: Oct. 30, 2026]
